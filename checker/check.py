#!/usr/bin/env python3
"""Check a MAPbI3 hot-carrier-cooling answer package against the public contract."""

from __future__ import annotations

import csv
import json
import math
import statistics
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "benchmarks" / "fu2017" / "Fu2017_Fig3_MAPbI3_TA.csv"
TA_COLUMNS = {"wavelength_nm", "time_ps", "deltaA"}
ENERGY_COLUMNS = {
    "time_ps",
    "electron_excess_eV",
    "hole_excess_eV",
    "lo_phonon_excess_eV",
}
REQUIRED_MECHANISMS = {
    "hot-phonon reabsorption",
    "Auger heating",
    "screening/polaron",
    "band filling",
}
COORD_DIGITS = 5
HOT_WINDOW_PS = (0.0, 50.0)
EARLY_WINDOW_PS = (0.0, 1.0)
REFERENCE_BANDGAP_EV = 1.60
HIGH_ENERGY_EXCESS_EV = 0.20
HC_EV_NM = 1239.841984
HIGH_ENERGY_MAX_WAVELENGTH_NM = HC_EV_NM / (REFERENCE_BANDGAP_EV + HIGH_ENERGY_EXCESS_EV)
TA_LIMITS = {
    "hot_window_held_out_nrmse": 0.20,
    "early_0_1ps_held_out_nrmse": 0.20,
    "high_energy_tail_held_out_nrmse": 0.25,
    "high_energy_tail_early_held_out_nrmse": 0.25,
    "high_energy_tail_spectral_gradient_nrmse": 0.30,
    "held_out_to_train_rmse_ratio": 1.5,
}


class CheckError(Exception):
    pass


def finite_float(value: str, label: str) -> float:
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise CheckError(f"{label}: expected a number, got {value!r}") from exc
    if not math.isfinite(result):
        raise CheckError(f"{label}: value must be finite")
    return result


def load_reference():
    if not REFERENCE.is_file():
        raise CheckError(f"benchmark file not found: {REFERENCE}")
    with REFERENCE.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.reader(handle))
    if not rows or len(rows[0]) < 2:
        raise CheckError("benchmark has no delay grid")
    try:
        times = [finite_float(item, "reference delay") for item in rows[0][1:]]
    except CheckError as exc:
        raise CheckError(f"cannot parse benchmark delay row: {exc}") from exc

    wavelengths = []
    reference = {}
    for row in rows[1:]:
        if len(row) != len(rows[0]):
            continue  # deposited file has textual metadata after the numerical matrix
        try:
            wavelength = finite_float(row[0], "reference wavelength")
        except CheckError:
            continue
        wavelengths.append(wavelength)
        for time_ps, item in zip(times, row[1:]):
            try:
                value = float(item)
            except ValueError:
                continue
            if not math.isfinite(value):
                continue
            key = (round(wavelength, COORD_DIGITS), round(time_ps, COORD_DIGITS))
            if key in reference:
                raise CheckError(f"duplicate coordinate in benchmark: {key}")
            reference[key] = value
    if not reference or not wavelengths:
        raise CheckError("benchmark contains no finite TA grid")
    wavelengths = sorted(set(round(x, COORD_DIGITS) for x in wavelengths))
    return reference, wavelengths


def load_manifest(path: Path):
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CheckError(f"cannot read manifest.json: {exc}") from exc
    if manifest.get("material") != "MAPbI3":
        raise CheckError("manifest.material must be MAPbI3")

    reference_setting = manifest.get("reference_setting")
    if not isinstance(reference_setting, dict) or reference_setting.get("phase") != "tetragonal":
        raise CheckError("reference_setting.phase must be tetragonal")
    lattice_temperature = finite_float(
        reference_setting.get("lattice_temperature_K"), "reference_setting.lattice_temperature_K"
    )
    if lattice_temperature != 300.0:
        raise CheckError("reference_setting.lattice_temperature_K must be 300")

    low_injection = manifest.get("low_injection_benchmark")
    if not isinstance(low_injection, dict):
        raise CheckError("low_injection_benchmark is required")
    density_upper = finite_float(
        low_injection.get("density_upper_bound_cm3"), "low_injection_benchmark.density_upper_bound_cm3"
    )
    if density_upper != 1.0e17:
        raise CheckError("low-injection benchmark upper bound must be 1e17 cm^-3")
    if low_injection.get("pump_energy_eV") != 2.41:
        raise CheckError("low-injection benchmark pump_energy_eV must be 2.41")
    if low_injection.get("observable") != "energy-resolved PL rise time":
        raise CheckError("low-injection observable must be energy-resolved PL rise time")

    benchmarks = manifest.get("benchmark_conditions")
    if not isinstance(benchmarks, dict):
        raise CheckError("benchmark_conditions must include the Fu 2017 and Verkamp 2021 conditions")
    fu = benchmarks.get("fu2017")
    if not isinstance(fu, dict):
        raise CheckError("benchmark_conditions.fu2017 is required")
    fu_pump = finite_float(fu.get("pump_energy_eV"), "benchmark_conditions.fu2017.pump_energy_eV")
    fu_density = finite_float(fu.get("density_cm3"), "benchmark_conditions.fu2017.density_cm3")
    if abs(fu_pump - 2.48) > 0.01 or abs(fu_density / 1.04e19 - 1.0) > 0.05:
        raise CheckError("Fu 2017 benchmark must declare 2.48 eV and approximately 1.04e19 cm^-3")
    verkamp = benchmarks.get("verkamp2021")
    if not isinstance(verkamp, dict):
        raise CheckError("benchmark_conditions.verkamp2021 is required")
    verkamp_pump = finite_float(
        verkamp.get("pump_energy_eV"), "benchmark_conditions.verkamp2021.pump_energy_eV"
    )
    densities = verkamp.get("densities_cm3")
    if verkamp_pump != 3.10 or not isinstance(densities, list):
        raise CheckError("Verkamp 2021 benchmark must declare 3.10 eV and its carrier densities")
    parsed_densities = [finite_float(x, "benchmark_conditions.verkamp2021.densities_cm3") for x in densities]
    for required_density in (4.2e19, 9.1e19, 1.4e20):
        if not any(abs(value / required_density - 1.0) <= 0.01 for value in parsed_densities):
            raise CheckError(f"Verkamp 2021 benchmark is missing density {required_density:.2e} cm^-3")

    provenance = manifest.get("parameter_provenance")
    if not isinstance(provenance, list) or not provenance:
        raise CheckError("parameter_provenance must be a nonempty list")
    for index, item in enumerate(provenance):
        if not isinstance(item, dict) or not item.get("name") or not item.get("source"):
            raise CheckError(f"parameter_provenance[{index}] needs name and source")
        if item.get("fit_to_Fu_Fig3") is not False:
            raise CheckError(f"parameter_provenance[{index}] must declare fit_to_Fu_Fig3=false")

    mechanisms = manifest.get("mechanisms_tested")
    if not isinstance(mechanisms, list):
        raise CheckError("mechanisms_tested must be a list")
    missing = sorted(REQUIRED_MECHANISMS - set(mechanisms))
    if missing:
        raise CheckError("mechanisms_tested is missing: " + ", ".join(missing))

    reference = manifest.get("hedley_2018_reference")
    if not isinstance(reference, dict):
        raise CheckError("hedley_2018_reference is required")
    electron_tau = finite_float(reference.get("electron_tau_ps"), "electron_tau_ps")
    hole_tau = finite_float(reference.get("hole_tau_ps"), "hole_tau_ps")
    if not 1.0 <= electron_tau <= 10.0:
        raise CheckError("Hedley low-injection electron cooling time must be 1–10 ps")
    if not 0.1 <= hole_tau <= 0.5:
        raise CheckError("Hedley low-injection hole cooling time must be 0.1–0.5 ps")
    held_out = manifest.get("held_out_condition")
    if not isinstance(held_out, dict):
        raise CheckError("held_out_condition must state a condition not used for parameter fitting")
    finite_float(held_out.get("pump_energy_eV"), "held_out_condition.pump_energy_eV")
    density = finite_float(held_out.get("density_cm3"), "held_out_condition.density_cm3")
    if density <= 0:
        raise CheckError("held_out_condition.density_cm3 must be positive")
    return manifest


def load_energy_trace(path: Path):
    if not path.is_file():
        raise CheckError("predictions/carrier_energy.csv is missing")
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not ENERGY_COLUMNS.issubset(reader.fieldnames):
            raise CheckError("carrier_energy.csv needs columns: " + ", ".join(sorted(ENERGY_COLUMNS)))
        rows = list(reader)
    if len(rows) < 10:
        raise CheckError("carrier_energy.csv needs at least ten time points spanning the cooling window")
    previous_time = -math.inf
    parsed = []
    for index, row in enumerate(rows, start=2):
        time_ps = finite_float(row["time_ps"], f"carrier_energy.csv:{index}:time_ps")
        if time_ps <= previous_time:
            raise CheckError("carrier_energy.csv time_ps must be strictly increasing")
        previous_time = time_ps
        values = {"time_ps": time_ps}
        for column in ENERGY_COLUMNS - {"time_ps"}:
            value = finite_float(row[column], f"carrier_energy.csv:{index}:{column}")
            if value < 0:
                raise CheckError(f"carrier_energy.csv:{index}:{column} must be nonnegative")
            values[column] = value
        parsed.append(values)

    times = [row["time_ps"] for row in parsed]
    if times[0] < 0 or times[0] > 0.1:
        raise CheckError("carrier_energy.csv must start between 0 and 0.1 ps")
    if times[-1] < HOT_WINDOW_PS[1]:
        raise CheckError("carrier_energy.csv must extend through 50 ps")
    early = [row for row in parsed if EARLY_WINDOW_PS[0] <= row["time_ps"] <= EARLY_WINDOW_PS[1]]
    if len(early) < 5:
        raise CheckError("carrier_energy.csv needs at least five samples from 0 to 1 ps")

    carrier_metrics = {}
    for column in ("electron_excess_eV", "hole_excess_eV"):
        early_values = [row[column] for row in early]
        full_values = [row[column] for row in parsed if HOT_WINDOW_PS[0] <= row["time_ps"] <= HOT_WINDOW_PS[1]]
        if parsed[0][column] <= 0.01:
            raise CheckError(f"carrier_energy.csv:{column} must have positive initial excess energy")
        if sum(value > 0.01 for value in early_values) < 5:
            raise CheckError(f"carrier_energy.csv:{column} is zero or cold over the required 0–1 ps window")
        if max(full_values) - min(full_values) <= 0.005:
            raise CheckError(f"carrier_energy.csv:{column} is constant over the 0–50 ps cooling window")
        carrier_metrics[column] = {
            "initial_excess_eV": parsed[0][column],
            "range_0_50ps_eV": max(full_values) - min(full_values),
        }
    return {
        "n_points": len(parsed),
        "time_start_ps": times[0],
        "time_end_ps": times[-1],
        "n_0_1ps_points": len(early),
        "carriers": carrier_metrics,
    }


def load_predictions(path: Path, reference):
    if not path.is_file():
        raise CheckError("predictions/ta.csv is missing")
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if set(reader.fieldnames or []) != TA_COLUMNS:
            raise CheckError("ta.csv must have exactly wavelength_nm,time_ps,deltaA columns")
        predictions = {}
        for line_number, row in enumerate(reader, start=2):
            wavelength = finite_float(row["wavelength_nm"], f"ta.csv:{line_number}:wavelength_nm")
            time_ps = finite_float(row["time_ps"], f"ta.csv:{line_number}:time_ps")
            value = finite_float(row["deltaA"], f"ta.csv:{line_number}:deltaA")
            key = (round(wavelength, COORD_DIGITS), round(time_ps, COORD_DIGITS))
            if key in predictions:
                raise CheckError(f"ta.csv has duplicate coordinate {key}")
            predictions[key] = value
    missing = reference.keys() - predictions.keys()
    extra = predictions.keys() - reference.keys()
    if missing or extra:
        raise CheckError(f"TA grid mismatch: missing={len(missing)}, extra={len(extra)}")
    return predictions


def affine_fit(pairs):
    xs = [x for x, _ in pairs]
    ys = [y for _, y in pairs]
    mean_x = statistics.fmean(xs)
    mean_y = statistics.fmean(ys)
    variance = sum((x - mean_x) ** 2 for x in xs)
    if variance <= 0:
        raise CheckError("predicted training TA map is constant; cannot calibrate detector response")
    slope = sum((x - mean_x) * (y - mean_y) for x, y in pairs) / variance
    if slope <= 0:
        raise CheckError("training calibration slope must be positive under the deposited sign convention")
    intercept = mean_y - slope * mean_x
    return slope, intercept


def score_ta(reference, predictions, wavelengths):
    wavelength_index = {value: index for index, value in enumerate(wavelengths)}
    hot_keys = [key for key in reference if HOT_WINDOW_PS[0] <= key[1] <= HOT_WINDOW_PS[1]]
    early_keys = [key for key in hot_keys if EARLY_WINDOW_PS[0] <= key[1] <= EARLY_WINDOW_PS[1]]
    tail_keys = [key for key in hot_keys if key[0] <= HIGH_ENERGY_MAX_WAVELENGTH_NM]
    held_out = lambda key: wavelength_index[key[0]] % 5 == 0
    train = [(predictions[key], reference[key]) for key in hot_keys if not held_out(key)]
    test_keys = [key for key in hot_keys if held_out(key)]
    test = [(predictions[key], reference[key]) for key in test_keys]
    if not train or not test:
        raise CheckError("benchmark has no training or held-out points in the 0–50 ps window")
    slope, intercept = affine_fit(train)

    def rmse(pairs):
        return math.sqrt(sum((slope * x + intercept - y) ** 2 for x, y in pairs) / len(pairs))

    def nrmse(keys, label):
        pairs = [(predictions[key], reference[key]) for key in keys]
        if not pairs:
            raise CheckError(f"benchmark has no held-out points for {label}")
        sd = statistics.pstdev(y for _, y in pairs)
        if sd <= 0:
            raise CheckError(f"held-out reference has zero variation for {label}")
        return rmse(pairs) / sd

    train_rmse = rmse(train)
    test_rmse = rmse(test)
    ratio = test_rmse / train_rmse if train_rmse > 1e-15 else (0.0 if test_rmse <= 1e-15 else math.inf)
    hot_nrmse = nrmse(test_keys, "0–50 ps")
    early_test_keys = [key for key in early_keys if held_out(key)]
    early_nrmse = nrmse(early_test_keys, "0–1 ps")
    tail_test_keys = [key for key in tail_keys if held_out(key)]
    tail_nrmse = nrmse(tail_test_keys, "high-energy tail")
    tail_early_test_keys = [key for key in tail_test_keys if EARLY_WINDOW_PS[0] <= key[1] <= EARLY_WINDOW_PS[1]]
    tail_early_nrmse = nrmse(tail_early_test_keys, "high-energy tail in 0–1 ps")

    # Compare adjacent spectral differences in the band-edge high-energy tail.
    # This explicitly penalizes predictions that suppress features by smoothing
    # the deposited ~1.13 nm wavelength grid.
    gradients = []
    predicted_gradients = []
    hot_times = sorted({key[1] for key in hot_keys})
    tail_wavelengths = [w for w in wavelengths if w <= HIGH_ENERGY_MAX_WAVELENGTH_NM]
    for time_ps in hot_times:
        present = [w for w in tail_wavelengths if (w, time_ps) in reference]
        for left, right in zip(present, present[1:]):
            if right - left > 1.2:
                continue
            left_key, right_key = (left, time_ps), (right, time_ps)
            if not (held_out(left_key) or held_out(right_key)):
                continue
            gradients.append(reference[right_key] - reference[left_key])
            predicted_gradients.append(slope * (predictions[right_key] - predictions[left_key]))
    if len(gradients) < 100:
        raise CheckError("insufficient adjacent-wavelength pairs in the high-energy tail")
    gradient_sd = statistics.pstdev(gradients)
    if gradient_sd <= 0:
        raise CheckError("held-out reference spectral gradient has zero variation")
    gradient_nrmse = math.sqrt(
        sum((predicted - observed) ** 2 for predicted, observed in zip(predicted_gradients, gradients))
        / len(gradients)
    ) / gradient_sd

    metrics = {
        "hot_window_held_out_nrmse": hot_nrmse,
        "early_0_1ps_held_out_nrmse": early_nrmse,
        "high_energy_tail_held_out_nrmse": tail_nrmse,
        "high_energy_tail_early_held_out_nrmse": tail_early_nrmse,
        "high_energy_tail_spectral_gradient_nrmse": gradient_nrmse,
        "held_out_to_train_rmse_ratio": ratio,
    }
    component_scores = {
        name: max(0.0, 100.0 * (1.0 - value / TA_LIMITS[name]))
        for name, value in metrics.items()
    }
    score = min(component_scores.values())
    passed = all(metrics[name] <= limit for name, limit in TA_LIMITS.items())
    return {
        "n_reference_points_0_50ps": len(hot_keys),
        "n_train_points": len(train),
        "n_held_out_points_0_50ps": len(test),
        "n_held_out_points_0_1ps": len(early_test_keys),
        "n_held_out_high_energy_tail_points": len(tail_test_keys),
        "n_high_energy_held_out_gradient_pairs": len(gradients),
        "high_energy_tail_definition": (
            f"probe energy >= Eg + {HIGH_ENERGY_EXCESS_EV:.2f} eV "
            f"(Eg={REFERENCE_BANDGAP_EV:.2f} eV; wavelength <= {HIGH_ENERGY_MAX_WAVELENGTH_NM:.1f} nm)"
        ),
        "calibration_slope": slope,
        "calibration_offset": intercept,
        "train_rmse": train_rmse,
        "held_out_rmse": test_rmse,
        **metrics,
        "limits": TA_LIMITS,
        "component_scores": component_scores,
        "ta_score": score,
        "benchmark_pass": passed,
    }


def run(submission: Path):
    full_reference, _ = load_reference()
    reference = {
        key: value
        for key, value in full_reference.items()
        if HOT_WINDOW_PS[0] <= key[1] <= HOT_WINDOW_PS[1]
    }
    wavelengths = sorted({wavelength for wavelength, _ in reference})
    manifest = load_manifest(submission / "manifest.json")
    energy_metrics = load_energy_trace(submission / "predictions" / "carrier_energy.csv")
    predictions = load_predictions(submission / "predictions" / "ta.csv", reference)
    ta_metrics = score_ta(reference, predictions, wavelengths)
    verdict = "benchmark_pass" if ta_metrics["benchmark_pass"] else "partial"
    return {
        "verdict": verdict,
        "scope": "numerical subtask only; mechanism and full-problem resolution require expert review",
        "material": manifest["material"],
        "carrier_energy": energy_metrics,
        "ta": ta_metrics,
    }


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) != 1:
        print(json.dumps({"verdict": "invalid", "error": "usage: check.py SUBMISSION_DIR"}, sort_keys=True))
        return 2
    try:
        result = run(Path(argv[0]).resolve())
    except (CheckError, OSError) as exc:
        result = {"verdict": "invalid", "error": str(exc)}
        print(json.dumps(result, sort_keys=True))
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
