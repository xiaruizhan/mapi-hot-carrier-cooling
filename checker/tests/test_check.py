#!/usr/bin/env python3
"""Calibration and red-team tests for the public checker."""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "checker" / "check.py"
REFERENCE = ROOT / "benchmarks" / "fu2017" / "Fu2017_Fig3_MAPbI3_TA.csv"


def reference_rows():
    with REFERENCE.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.reader(handle))
    times = [float(x) for x in rows[0][1:]]
    result = []
    for row in rows[1:]:
        if len(row) != len(rows[0]):
            continue
        try:
            wavelength = float(row[0])
        except ValueError:
            continue
        for time_ps, raw in zip(times, row[1:]):
            if not 0.0 <= time_ps <= 50.0:
                continue
            try:
                value = float(raw)
            except ValueError:
                continue
            if value == value and abs(value) != float("inf"):
                result.append((wavelength, time_ps, value))
    return result


def write_submission(directory: Path, mutate=None):
    (directory / "predictions").mkdir(parents=True)
    manifest = {
        "material": "MAPbI3",
        "reference_setting": {"phase": "tetragonal", "lattice_temperature_K": 300},
        "low_injection_benchmark": {
            "density_upper_bound_cm3": 1.0e17,
            "pump_energy_eV": 2.41,
            "observable": "energy-resolved PL rise time",
        },
        "benchmark_conditions": {
            "fu2017": {"pump_energy_eV": 2.48, "density_cm3": 1.04e19},
            "verkamp2021": {
                "pump_energy_eV": 3.10,
                "densities_cm3": [4.2e19, 9.1e19, 1.4e20],
            },
        },
        "parameter_provenance": [
            {"name": "LO energy", "source": "https://doi.org/10.1038/s41467-017-01360-3", "fit_to_Fu_Fig3": False}
        ],
        "mechanisms_tested": ["hot-phonon reabsorption", "Auger heating", "screening/polaron", "band filling"],
        "hedley_2018_reference": {"electron_tau_ps": 3.0, "hole_tau_ps": 0.3},
        "held_out_condition": {"pump_energy_eV": 2.7, "density_cm3": 2.0e18},
    }
    if mutate == "bad_tau":
        manifest["hedley_2018_reference"]["electron_tau_ps"] = 30.0
    if mutate == "missing_verkamp":
        del manifest["benchmark_conditions"]["verkamp2021"]
    (directory / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

    energy_path = directory / "predictions" / "carrier_energy.csv"
    energy_times = [0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 2.0, 5.0, 10.0, 25.0, 50.0]
    if mutate == "constant_zero_three_rows":
        energy_times = [0.0, 1.0, 50.0]
    with energy_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["time_ps", "electron_excess_eV", "hole_excess_eV", "lo_phonon_excess_eV"])
        for i, time_ps in enumerate(energy_times):
            electron = 0.04 + 0.76 * (2.718281828 ** (-time_ps / 4.0))
            hole = 0.04 + 0.46 * (2.718281828 ** (-time_ps / 0.8))
            phonon = 0.02 * (2.718281828 ** (-time_ps / 1.5))
            if mutate == "negative_energy" and i == 5:
                electron = -0.01
            if mutate in {"constant_zero_three_rows", "constant_zero_trace"} or (
                mutate == "zero_energy_early" and time_ps <= 1.0
            ):
                electron = hole = phonon = 0.0
            writer.writerow([time_ps, electron, hole, phonon])

    ta_path = directory / "predictions" / "ta.csv"
    reference = reference_rows()
    by_time = {}
    by_wavelength = {}
    for wavelength, time_ps, value in reference:
        by_time.setdefault(time_ps, []).append((wavelength, value))
        by_wavelength.setdefault(wavelength, []).append((time_ps, value))
    frozen_values = {
        wavelength: min(points, key=lambda point: abs(point[0] - 0.1))[1]
        for wavelength, points in by_wavelength.items()
    }
    smoothed = {}
    for time_ps, points in by_time.items():
        points.sort()
        for index, (wavelength, _) in enumerate(points):
            adjacent = points[max(0, index - 1):min(len(points), index + 2)]
            neighborhood = [point for point in adjacent if abs(point[0] - wavelength) <= 1.2]
            smoothed[(wavelength, time_ps)] = sum(value for _, value in neighborhood) / len(neighborhood)
    with ta_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "time_ps", "deltaA"])
        for wavelength, time_ps, value in reference:
            if mutate == "wrong_time_unit":
                time_ps *= 1000.0
            if mutate == "zero_ta_early" and 0.0 <= time_ps <= 1.0:
                value = 0.0
            elif mutate == "freeze_high_energy_tail" and wavelength <= 688.8 and 0.0 <= time_ps <= 50.0:
                value = frozen_values[wavelength]
            elif mutate == "smooth_adjacent_wavelengths":
                value = smoothed[(wavelength, time_ps)]
            writer.writerow([wavelength, time_ps, value])


def run_checker(directory: Path):
    completed = subprocess.run(
        [sys.executable, "-I", str(CHECKER), str(directory)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    try:
        payload = json.loads(completed.stdout.strip().splitlines()[-1])
    except (IndexError, json.JSONDecodeError) as exc:
        raise AssertionError(f"checker emitted no JSON verdict: {completed.stdout}\n{completed.stderr}") from exc
    return completed.returncode, payload


def main():
    with tempfile.TemporaryDirectory(prefix="openrsi-hotcarrier-check-") as temp:
        root = Path(temp)
        write_submission(root / "calibration")
        code, result = run_checker(root / "calibration")
        assert code == 0 and result["verdict"] == "benchmark_pass", result
        assert result["ta"]["hot_window_held_out_nrmse"] < 1e-12, result
        assert result["ta"]["early_0_1ps_held_out_nrmse"] < 1e-12, result
        assert result["ta"]["high_energy_tail_spectral_gradient_nrmse"] < 1e-12, result
        print("PASS: exact-reference calibration reaches benchmark_pass (mechanics only; no solution credit)")

        for mutation in ("wrong_time_unit", "negative_energy", "bad_tau", "missing_verkamp"):
            candidate = root / mutation
            write_submission(candidate, mutation)
            code, result = run_checker(candidate)
            assert code != 0 and result["verdict"] == "invalid", (mutation, result)
            print(f"PASS: red-team mutation {mutation} rejected as invalid")

        missing = root / "missing_file"
        write_submission(missing)
        (missing / "predictions" / "carrier_energy.csv").unlink()
        code, result = run_checker(missing)
        assert code != 0 and result["verdict"] == "invalid", result
        print("PASS: missing carrier-resolved energy trace rejected as invalid")

        for mutation in ("constant_zero_three_rows", "constant_zero_trace", "zero_energy_early"):
            candidate = root / mutation
            write_submission(candidate, mutation)
            code, result = run_checker(candidate)
            assert code != 0 and result["verdict"] == "invalid", (mutation, result)
            print(f"PASS: red-team mutation {mutation} rejected as invalid")

        ta_mutations = {
            "zero_ta_early": "early_0_1ps_held_out_nrmse",
            "freeze_high_energy_tail": "high_energy_tail_held_out_nrmse",
            "smooth_adjacent_wavelengths": "high_energy_tail_spectral_gradient_nrmse",
        }
        for mutation, failing_metric in ta_mutations.items():
            candidate = root / mutation
            write_submission(candidate, mutation)
            code, result = run_checker(candidate)
            assert code == 0 and result["verdict"] == "partial", (mutation, result)
            assert not result["ta"]["benchmark_pass"], (mutation, result)
            assert result["ta"][failing_metric] > result["ta"]["limits"][failing_metric], (mutation, result)
            observed = result["ta"][failing_metric]
            limit = result["ta"]["limits"][failing_metric]
            print(f"PASS: red-team mutation {mutation} fails benchmark_pass ({observed:.3f} > {limit:.2f})")
    print("All checker calibration and red-team tests passed.")


if __name__ == "__main__":
    main()
