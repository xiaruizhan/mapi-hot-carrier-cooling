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
    "pump_energy_eV",
    "n0_cm3",
    "time_after_t0_ps",
    "electron_density_cm3",
    "hole_density_cm3",
    "electron_mean_kinetic_eV",
    "hole_mean_kinetic_eV",
    "electron_equilibrium_mean_kinetic_eV",
    "hole_equilibrium_mean_kinetic_eV",
    "lo_phonon_excess_eV",
}
STANDARD_PUMP_ENERGIES = (2.41, 2.48, 3.10)
STANDARD_DENSITIES = (1.0e16, 1.0e17, 1.0e18, 1.04e19, 4.2e19, 9.1e19, 1.4e20)
LOW_REFERENCE_DENSITY = 1.0e16
LOW_INJECTION_BOUND = 1.0e17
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

HEDLEY_TARGETS_PS = {2.06: 0.120, 1.77: 0.330, 1.57: 0.655}

# These are task acceptance bands around the approximate published curves, not
# experimental confidence intervals. The 9.1e19 hole plateau range deliberately
# includes the prose (~1500 K) and Figure 3 caption (~2000 K) descriptions.
VERKAMP_CHECKS = (
    ("verkamp_4.2e19_hole_censor", 4.2e19, "hole_temperature_K", 0.4, None, 1000.0),
    ("verkamp_4.2e19_electron_0.1ps", 4.2e19, "electron_temperature_K", 0.1, 1000.0, 2000.0),
    ("verkamp_4.2e19_electron_1ps", 4.2e19, "electron_temperature_K", 1.0, 600.0, 1200.0),
    ("verkamp_4.2e19_electron_3ps", 4.2e19, "electron_temperature_K", 3.0, 500.0, 1000.0),
    ("verkamp_9.1e19_hole_initial", 9.1e19, "hole_temperature_K", 0.1, 3500.0, 6000.0),
    ("verkamp_9.1e19_hole_1ps", 9.1e19, "hole_temperature_K", 1.0, 1200.0, 2000.0),
    ("verkamp_9.1e19_hole_plateau_1.5ps", 9.1e19, "hole_temperature_K", 1.5, 1200.0, 2200.0),
    ("verkamp_9.1e19_hole_plateau_2ps", 9.1e19, "hole_temperature_K", 2.0, 1200.0, 2200.0),
    ("verkamp_9.1e19_hole_plateau_3ps", 9.1e19, "hole_temperature_K", 3.0, 1200.0, 2200.0),
    ("verkamp_9.1e19_electron_0.1ps", 9.1e19, "electron_temperature_K", 0.1, 1000.0, 2000.0),
    ("verkamp_9.1e19_electron_1ps", 9.1e19, "electron_temperature_K", 1.0, 600.0, 1200.0),
    ("verkamp_9.1e19_electron_3ps", 9.1e19, "electron_temperature_K", 3.0, 500.0, 1100.0),
    ("verkamp_1.4e20_hole_0.1ps", 1.4e20, "hole_temperature_K", 0.1, 6000.0, 8000.0),
    ("verkamp_1.4e20_hole_1ps", 1.4e20, "hole_temperature_K", 1.0, 2800.0, 4200.0),
    ("verkamp_1.4e20_hole_3ps", 1.4e20, "hole_temperature_K", 3.0, 2300.0, 3600.0),
    ("verkamp_1.4e20_electron_0.1ps", 1.4e20, "electron_temperature_K", 0.1, 1500.0, 2400.0),
    ("verkamp_1.4e20_electron_1ps", 1.4e20, "electron_temperature_K", 1.0, 700.0, 1300.0),
    ("verkamp_1.4e20_electron_3ps", 1.4e20, "electron_temperature_K", 3.0, 600.0, 1100.0),
)

VERKAMP_HELDOUT_LABEL = "Verkamp2021 3.10 eV, 9.1e19 cm^-3 carrier-resolved onset"
EXPERIMENTAL_COLUMNS = {"benchmark", "pump_energy_eV", "density_cm3", "observable", "coordinate", "value"}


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
    if finite_float(reference_setting.get("lattice_temperature_K"), "reference_setting.lattice_temperature_K") != 300.0:
        raise CheckError("reference_setting.lattice_temperature_K must be 300")
    if reference_setting.get("band_dispersion") != "fixed 300 K tetragonal SOC-inclusive dilute-limit dispersion":
        raise CheckError("reference_setting must declare the fixed SOC-inclusive dilute-limit dispersion")
    if reference_setting.get("band_edges") != "CBM and VBM of the same fixed dispersion":
        raise CheckError("reference_setting.band_edges must use the CBM and VBM of that dispersion")

    low_injection = manifest.get("low_injection_benchmark")
    if not isinstance(low_injection, dict):
        raise CheckError("low_injection_benchmark is required")
    if finite_float(low_injection.get("reference_density_cm3"), "low_injection_benchmark.reference_density_cm3") != LOW_REFERENCE_DENSITY:
        raise CheckError("A_low(E_p) must use the fixed n_ref=1e16 cm^-3 at every pump energy")
    if finite_float(low_injection.get("density_upper_bound_cm3"), "low_injection_benchmark.density_upper_bound_cm3") != LOW_INJECTION_BOUND:
        raise CheckError("the low-injection regime boundary must be 1e17 cm^-3")
    if low_injection.get("observable") != "energy-resolved PL rise time":
        raise CheckError("low-injection observable must be energy-resolved PL rise time")

    sweep = manifest.get("standardized_sweep")
    if not isinstance(sweep, dict):
        raise CheckError("standardized_sweep is required")
    pump_energies = sweep.get("pump_energies_eV")
    densities = sweep.get("densities_cm3")
    if pump_energies != list(STANDARD_PUMP_ENERGIES) or densities != list(STANDARD_DENSITIES):
        raise CheckError("standardized_sweep must use the fixed 3-pump by 7-density grid")
    if sweep.get("intensity_envelope") != "Gaussian" or sweep.get("intensity_fwhm_fs") != 50:
        raise CheckError("standardized pump must be a 50 fs intensity-FWHM Gaussian")
    if sweep.get("polarization") != "linear in-plane [100]":
        raise CheckError("standardized pump polarization must be linear in-plane [100]")
    if sweep.get("time_zero") != "maximum of pump intensity" or sweep.get("t0_ps") != 0.10:
        raise CheckError("standardized t=0 and t0=0.10 ps conventions must be declared exactly")
    if sweep.get("trajectory_kind") != "intrinsic_deconvolved":
        raise CheckError("A_part and A_cool require intrinsic, deconvolved trajectories")
    forward = manifest.get("experimental_forward_model")
    if not isinstance(forward, dict) or (
        forward.get("Hedley2018_IRF_fwhm_fs") != 244
        or forward.get("Verkamp2021_IRF_fwhm_fs") != 100
        or forward.get("convolve_only_measured_observables") is not True
    ):
        raise CheckError("use the Hedley 244 fs and Verkamp 100 fs responses only for forward-observable comparisons")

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
        if item.get("fit_to_Fu_Fig3") is not False or item.get("fit_to_heldout_condition") is not False:
            raise CheckError(f"parameter_provenance[{index}] must exclude Fu Fig. 3 and the held-out condition")

    mechanisms = manifest.get("mechanisms_tested")
    if not isinstance(mechanisms, list):
        raise CheckError("mechanisms_tested must be a list")
    missing = sorted(REQUIRED_MECHANISMS - set(mechanisms))
    if missing:
        raise CheckError("mechanisms_tested is missing: " + ", ".join(missing))

    held_out = manifest.get("held_out_condition")
    if not isinstance(held_out, dict):
        raise CheckError("held_out_condition must identify the measured cross-density holdout")
    if (
        held_out.get("source") != "Verkamp2021"
        or finite_float(held_out.get("pump_energy_eV"), "held_out_condition.pump_energy_eV") != 3.10
        or finite_float(held_out.get("density_cm3"), "held_out_condition.density_cm3") != 9.1e19
        or held_out.get("excluded_from_parameter_fit") is not True
    ):
        raise CheckError("held-out condition must be Verkamp 2021 at 3.10 eV and 9.1e19 cm^-3, excluded from fitting")
    fit_conditions = manifest.get("parameter_fit_conditions")
    if not isinstance(fit_conditions, list) or not fit_conditions:
        raise CheckError("parameter_fit_conditions must list the measured conditions used for fitting")
    for index, condition in enumerate(fit_conditions):
        if not isinstance(condition, dict) or not condition.get("source"):
            raise CheckError(f"parameter_fit_conditions[{index}] needs a source")
        pump = finite_float(condition.get("pump_energy_eV"), f"parameter_fit_conditions[{index}].pump_energy_eV")
        density = finite_float(condition.get("density_cm3"), f"parameter_fit_conditions[{index}].density_cm3")
        source = condition["source"]
        if source == "Fu2017":
            allowed = abs(pump - 2.48) < 1e-8 and abs(density / 1.04e19 - 1.0) < 0.01
        elif source == "Verkamp2021":
            allowed = abs(pump - 3.10) < 1e-8 and any(
                abs(density / allowed_density - 1.0) < 0.01 for allowed_density in (4.2e19, 1.4e20)
            )
        else:
            allowed = False
        if not allowed:
            raise CheckError(f"parameter_fit_conditions[{index}] must be a declared measured non-holdout condition")
        if abs(pump - 3.10) < 1e-8 and abs(density / 9.1e19 - 1.0) < 1e-8:
            raise CheckError("the held-out 3.10 eV, 9.1e19 cm^-3 condition appears in parameter_fit_conditions")
    return manifest


def load_energy_trace(path: Path):
    if not path.is_file():
        raise CheckError("predictions/carrier_energy.csv is missing")
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not ENERGY_COLUMNS.issubset(reader.fieldnames):
            raise CheckError("carrier_energy.csv needs columns: " + ", ".join(sorted(ENERGY_COLUMNS)))
        rows = list(reader)
    if len(rows) < 210:
        raise CheckError("carrier_energy.csv must contain the complete 21-condition theoretical sweep")
    groups = {}
    for index, row in enumerate(rows, start=2):
        pump = finite_float(row["pump_energy_eV"], f"carrier_energy.csv:{index}:pump_energy_eV")
        density = finite_float(row["n0_cm3"], f"carrier_energy.csv:{index}:n0_cm3")
        time_ps = finite_float(row["time_after_t0_ps"], f"carrier_energy.csv:{index}:time_after_t0_ps")
        values = {"pump_energy_eV": pump, "n0_cm3": density, "time_after_t0_ps": time_ps}
        for column in ENERGY_COLUMNS - {"pump_energy_eV", "n0_cm3", "time_after_t0_ps"}:
            value = finite_float(row[column], f"carrier_energy.csv:{index}:{column}")
            if value < 0:
                raise CheckError(f"carrier_energy.csv:{index}:{column} must be nonnegative")
            values[column] = value
        if values["electron_density_cm3"] <= 0 or values["hole_density_cm3"] <= 0:
            raise CheckError(f"carrier_energy.csv:{index}: carrier densities must be positive")
        if abs(values["electron_density_cm3"] / values["hole_density_cm3"] - 1.0) > 0.01:
            raise CheckError(f"carrier_energy.csv:{index}: intrinsic electron and hole densities must agree within 1 percent")
        if abs(values["electron_density_cm3"] / density - 1.0) > 0.01 and abs(time_ps) <= 1e-8:
            raise CheckError(f"carrier_energy.csv:{index}: n0_cm3 must equal the pair density at elapsed time zero")
        key = (round(pump, 8), round(density, 3))
        groups.setdefault(key, []).append(values)

    expected = {(round(p, 8), round(n, 3)) for p in STANDARD_PUMP_ENERGIES for n in STANDARD_DENSITIES}
    if set(groups) != expected:
        missing, extra = expected - set(groups), set(groups) - expected
        raise CheckError(f"carrier_energy.csv sweep mismatch: missing {len(missing)} and extra {len(extra)} conditions")

    conditions = []
    for key, trace in sorted(groups.items()):
        trace.sort(key=lambda row: row["time_after_t0_ps"])
        times = [row["time_after_t0_ps"] for row in trace]
        if any(b <= a for a, b in zip(times, times[1:])):
            raise CheckError(f"carrier_energy.csv condition {key} has repeated or unordered times")
        if len(trace) < 10 or abs(times[0]) > 1e-8 or abs(times[-1] - 50.0) > 1e-8:
            raise CheckError(f"carrier_energy.csv condition {key} must span elapsed time 0 to 50 ps with >=10 samples")
        if sum(0.0 <= time <= 1.0 for time in times) < 5:
            raise CheckError(f"carrier_energy.csv condition {key} needs >=5 samples in the first ps")

        def excess(row, species):
            return row[f"{species}_mean_kinetic_eV"] - row[f"{species}_equilibrium_mean_kinetic_eV"]

        initial_e = excess(trace[0], "electron")
        initial_h = excess(trace[0], "hole")
        if initial_e <= 0.01 or initial_h <= 0.01:
            raise CheckError(f"carrier_energy.csv condition {key} must have positive initial excess energies")
        for species in ("electron", "hole"):
            early = [excess(row, species) for row in trace if row["time_after_t0_ps"] <= 1.0]
            if sum(value > 0.01 for value in early) < 5:
                raise CheckError(f"carrier_energy.csv condition {key} has a zeroed or cold 0–1 ps {species} trace")
            values = [excess(row, species) for row in trace]
            if max(values) - min(values) <= 0.005:
                raise CheckError(f"carrier_energy.csv condition {key} has a constant {species} trace")

        def crossing(species):
            threshold = excess(trace[0], species) / math.e
            for left, right in zip(trace, trace[1:]):
                y0, y1 = excess(left, species), excess(right, species)
                if y0 > threshold >= y1:
                    fraction = (y0 - threshold) / (y0 - y1)
                    return left["time_after_t0_ps"] + fraction * (
                        right["time_after_t0_ps"] - left["time_after_t0_ps"]
                    )
            return None

        tau_e, tau_h = crossing("electron"), crossing("hole")
        conditions.append({
            "pump_energy_eV": trace[0]["pump_energy_eV"],
            "n0_cm3": trace[0]["n0_cm3"],
            "A_part": math.log(initial_h / initial_e),
            "tau_e_elapsed_ps": tau_e,
            "tau_h_elapsed_ps": tau_h,
            "tau_e_status": "crossed" if tau_e is not None else "right_censored_gt_50ps",
            "tau_h_status": "crossed" if tau_h is not None else "right_censored_gt_50ps",
            "A_cool": math.log(tau_e / tau_h) if tau_e is not None and tau_h is not None else None,
        })
    low_reference = {
        round(row["pump_energy_eV"], 8): row
        for row in conditions
        if round(row["n0_cm3"], 3) == round(LOW_REFERENCE_DENSITY, 3)
    }
    for row in conditions:
        reference = low_reference[round(row["pump_energy_eV"], 8)]
        row["A_part_low_reference"] = reference["A_part"]
        row["A_cool_low_reference"] = reference["A_cool"]
    return {
        "n_points": len(rows),
        "n_conditions": len(conditions),
        "time_semantics": "elapsed after t0=0.10 ps; intrinsic/deconvolved",
        "A_part_definition": "ln(H_h(t0)/H_e(t0))",
        "tau_definition": "first 1/e crossing elapsed from t0; right-censored if no crossing by 50 ps",
        "conditions": conditions,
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


def load_experimental_anchors(path: Path):
    if not path.is_file():
        raise CheckError("predictions/experimental_anchors.csv is missing")
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if set(reader.fieldnames or []) != EXPERIMENTAL_COLUMNS:
            raise CheckError("experimental_anchors.csv needs exactly: " + ", ".join(sorted(EXPERIMENTAL_COLUMNS)))
        rows = []
        exact_keys = set()
        for line_number, row in enumerate(reader, start=2):
            benchmark = row["benchmark"].strip()
            observable = row["observable"].strip()
            if not benchmark or not observable:
                raise CheckError(f"experimental_anchors.csv:{line_number}: benchmark and observable are required")
            pump = finite_float(row["pump_energy_eV"], f"experimental_anchors.csv:{line_number}:pump_energy_eV")
            coordinate = finite_float(row["coordinate"], f"experimental_anchors.csv:{line_number}:coordinate")
            value = finite_float(row["value"], f"experimental_anchors.csv:{line_number}:value")
            if value <= 0:
                raise CheckError(f"experimental_anchors.csv:{line_number}: predicted measurement must be positive")
            density_text = row["density_cm3"].strip().lower()
            density = None if density_text in {"", "unknown", "na"} else finite_float(
                density_text, f"experimental_anchors.csv:{line_number}:density_cm3"
            )
            if density is not None and density <= 0:
                raise CheckError(f"experimental_anchors.csv:{line_number}: density must be positive")
            key = (benchmark, round(pump, 8), None if density is None else round(math.log10(density), 8),
                   observable, round(coordinate, 6))
            if key in exact_keys:
                raise CheckError(f"experimental_anchors.csv has duplicate row {key}")
            exact_keys.add(key)
            rows.append({
                "benchmark": benchmark,
                "pump_energy_eV": pump,
                "density_cm3": density,
                "observable": observable,
                "coordinate": coordinate,
                "value": value,
            })
    return rows


def score_experimental_anchors(rows):
    hedley = [row for row in rows if row["benchmark"] == "Hedley2018"
              and row["observable"] == "pl_rise_ps" and row["density_cm3"] is None
              and abs(row["pump_energy_eV"] - 2.41) < 1e-8]
    if len(hedley) < 15:
        raise CheckError("Hedley PL-rise prediction must cover at least 15 emission-energy channels")
    energies = [row["coordinate"] for row in hedley]
    if any(energy < 1.51 or energy > 2.18 for energy in energies):
        raise CheckError("Hedley PL-rise energies must lie within the published 1.51–2.18 eV interval")
    if min(energies) > 1.55 or max(energies) < 2.10:
        raise CheckError("Hedley PL-rise prediction must span the published 1.51–2.18 eV spectrum")

    def pl_band(energy):
        if energy >= 1.95:
            return 0.07, 0.30
        if energy >= 1.80:
            return 0.10, 0.40
        if energy >= 1.70:
            return 0.18, 0.45
        if energy >= 1.60:
            return 0.25, 0.85
        return 0.45, 0.95

    band_failures = []
    for row in hedley:
        low, high = pl_band(row["coordinate"])
        violation = max(low - row["value"], row["value"] - high, 0.0)
        if violation > 0:
            band_failures.append({"energy_eV": row["coordinate"], "value_ps": row["value"], "allowed_ps": [low, high]})

    def closest(rows_to_search, *, benchmark, pump, density, observable, coordinate, coord_tol):
        matches = []
        for row in rows_to_search:
            if row["benchmark"] != benchmark or row["observable"] != observable:
                continue
            if abs(row["pump_energy_eV"] - pump) > 1e-8:
                continue
            if density is None:
                if row["density_cm3"] is not None:
                    continue
            elif row["density_cm3"] is None or abs(row["density_cm3"] / density - 1.0) > 0.01:
                continue
            if abs(row["coordinate"] - coordinate) <= coord_tol:
                matches.append(row)
        if not matches:
            raise CheckError(f"missing experimental prediction at {benchmark}, {observable}, coordinate={coordinate}")
        matches.sort(key=lambda row: abs(row["coordinate"] - coordinate))
        if len(matches) > 1 and abs(matches[0]["coordinate"] - coordinate) == abs(matches[1]["coordinate"] - coordinate):
            raise CheckError(f"ambiguous experimental prediction at {benchmark}, {observable}, coordinate={coordinate}")
        return matches[0]

    hedley_metrics = {}
    hedley_ratios = []
    for energy, target in HEDLEY_TARGETS_PS.items():
        row = closest(rows, benchmark="Hedley2018", pump=2.41, density=None,
                      observable="pl_rise_ps", coordinate=energy, coord_tol=0.015)
        tolerance = max(0.050, 0.20 * target)
        deviation = abs(row["value"] - target)
        ratio = deviation / tolerance
        hedley_ratios.append(ratio)
        hedley_metrics[f"{energy:.2f}eV"] = {
            "predicted_ps": row["value"], "target_ps": target, "tolerance_ps": tolerance,
            "normalized_deviation": ratio, "pass": ratio <= 1.0,
        }
    anchor_rows = [closest(rows, benchmark="Hedley2018", pump=2.41, density=None,
                           observable="pl_rise_ps", coordinate=energy, coord_tol=0.015)
                   for energy in (2.06, 1.77, 1.57)]
    monotone = anchor_rows[0]["value"] < anchor_rows[1]["value"] < anchor_rows[2]["value"]
    hedley_pass = all(metric["pass"] for metric in hedley_metrics.values()) and not band_failures and monotone
    hedley = {
        "pass": hedley_pass,
        "n_emission_channels": len(hedley),
        "spectrum_energy_span_eV": [min(energies), max(energies)],
        "spectrum_envelope_failures": band_failures,
        "reported_anchor_times": hedley_metrics,
        "reported_anchor_order_2.06_lt_1.77_lt_1.57": monotone,
        "criterion": "three published points within max(50 fs, 20 percent), plus plotted-spectrum envelope",
    }

    verkamp_metrics = {}
    verkamp_failures = []
    for label, density, observable, time_ps, low, high in VERKAMP_CHECKS:
        row = closest(rows, benchmark="Verkamp2021", pump=3.10, density=density,
                      observable=observable, coordinate=time_ps, coord_tol=0.1000001)
        if low is None:
            passed = row["value"] <= high
            violation = max(row["value"] - high, 0.0)
            allowed = [None, high]
        else:
            passed = low <= row["value"] <= high
            violation = max(low - row["value"], row["value"] - high, 0.0)
            allowed = [low, high]
        verkamp_metrics[label] = {
            "predicted_K": row["value"], "allowed_K": allowed,
            "time_ps": row["coordinate"], "time_alignment_tolerance_ps": 0.10, "pass": passed,
        }
        if not passed:
            verkamp_failures.append(label)
    verkamp_by_density = {
        "verkamp_4.2e19": [key for key in verkamp_metrics if "4.2e19" in key],
        "verkamp_9.1e19_hole_onset": [key for key in verkamp_metrics if "9.1e19" in key],
        "verkamp_1.4e20": [key for key in verkamp_metrics if "1.4e20" in key],
    }
    verkamp_components = {
        label: {"pass": all(verkamp_metrics[key]["pass"] for key in keys),
                "checks": {key: verkamp_metrics[key] for key in keys}}
        for label, keys in verkamp_by_density.items()
    }
    components = {"hedley_pl_rise": hedley, **verkamp_components}
    return {
        "benchmark_pass": all(component["pass"] for component in components.values()),
        "held_out_condition_tested": VERKAMP_HELDOUT_LABEL,
        "components": components,
        "verkamp_failures": verkamp_failures,
        "tolerance_note": "all acceptance bands are task conventions, not source-reported confidence intervals",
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
    experimental_rows = load_experimental_anchors(submission / "predictions" / "experimental_anchors.csv")
    experimental_metrics = score_experimental_anchors(experimental_rows)
    benchmark_pass = ta_metrics["benchmark_pass"] and experimental_metrics["benchmark_pass"]
    verdict = "benchmark_pass" if benchmark_pass else "partial"
    return {
        "verdict": verdict,
        "scope": "numerical subtask only; mechanism and full-problem resolution require expert review",
        "material": manifest["material"],
        "carrier_energy": energy_metrics,
        "experimental_benchmarks": experimental_metrics,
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
