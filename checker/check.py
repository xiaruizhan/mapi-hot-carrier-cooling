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
    if len(rows) < 3:
        raise CheckError("carrier_energy.csv needs at least three time points")
    previous_time = -math.inf
    for index, row in enumerate(rows, start=2):
        time_ps = finite_float(row["time_ps"], f"carrier_energy.csv:{index}:time_ps")
        if time_ps <= previous_time:
            raise CheckError("carrier_energy.csv time_ps must be strictly increasing")
        previous_time = time_ps
        for column in ENERGY_COLUMNS - {"time_ps"}:
            value = finite_float(row[column], f"carrier_energy.csv:{index}:{column}")
            if value < 0:
                raise CheckError(f"carrier_energy.csv:{index}:{column} must be nonnegative")
    return len(rows)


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
    train, test = [], []
    for key, observed in reference.items():
        predicted = predictions[key]
        index = wavelength_index[key[0]]
        (test if index % 5 == 0 else train).append((predicted, observed))
    slope, intercept = affine_fit(train)

    def rmse(pairs):
        return math.sqrt(sum((slope * x + intercept - y) ** 2 for x, y in pairs) / len(pairs))

    train_rmse = rmse(train)
    test_rmse = rmse(test)
    test_sd = statistics.pstdev(y for _, y in test)
    if test_sd <= 0:
        raise CheckError("held-out reference has zero variation")
    nrmse = test_rmse / test_sd
    ratio = test_rmse / train_rmse if train_rmse > 1e-15 else (0.0 if test_rmse <= 1e-15 else math.inf)
    score = max(0.0, 100.0 * (1.0 - nrmse / 0.20))
    passed = nrmse <= 0.20 and ratio <= 1.5
    return {
        "n_reference_points": len(reference),
        "n_train_points": len(train),
        "n_held_out_points": len(test),
        "calibration_slope": slope,
        "calibration_offset": intercept,
        "train_rmse": train_rmse,
        "held_out_rmse": test_rmse,
        "held_out_reference_sd": test_sd,
        "held_out_nrmse": nrmse,
        "held_out_to_train_rmse_ratio": ratio,
        "ta_score": score,
        "benchmark_pass": passed,
    }


def run(submission: Path):
    reference, wavelengths = load_reference()
    manifest = load_manifest(submission / "manifest.json")
    n_energy = load_energy_trace(submission / "predictions" / "carrier_energy.csv")
    predictions = load_predictions(submission / "predictions" / "ta.csv", reference)
    ta_metrics = score_ta(reference, predictions, wavelengths)
    verdict = "benchmark_pass" if ta_metrics["benchmark_pass"] else "partial"
    return {
        "verdict": verdict,
        "scope": "numerical subtask only; mechanism and full-problem resolution require expert review",
        "material": manifest["material"],
        "n_carrier_energy_points": n_energy,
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
