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
    held_out = {
        "source": "Verkamp2021",
        "pump_energy_eV": 3.10,
        "density_cm3": 9.1e19,
        "excluded_from_parameter_fit": True,
    }
    if mutate == "arbitrary_heldout":
        held_out.update(pump_energy_eV=2.7, density_cm3=2.0e18)
    if mutate == "heldout_not_excluded":
        held_out["excluded_from_parameter_fit"] = False
    manifest = {
        "material": "MAPbI3",
        "reference_setting": {
            "phase": "tetragonal",
            "lattice_temperature_K": 300,
            "band_dispersion": "fixed 300 K tetragonal SOC-inclusive dilute-limit dispersion",
            "band_edges": "CBM and VBM of the same fixed dispersion",
        },
        "low_injection_benchmark": {
            "reference_density_cm3": 1.0e16,
            "density_upper_bound_cm3": 1.0e17,
            "observable": "energy-resolved PL rise time",
        },
        "standardized_sweep": {
            "pump_energies_eV": [2.41, 2.48, 3.10],
            "densities_cm3": [1.0e16, 1.0e17, 1.0e18, 1.04e19, 4.2e19, 9.1e19, 1.4e20],
            "intensity_envelope": "Gaussian",
            "intensity_fwhm_fs": 50,
            "polarization": "linear in-plane [100]",
            "time_zero": "maximum of pump intensity",
            "t0_ps": 0.10,
            "trajectory_kind": "intrinsic_deconvolved",
        },
        "benchmark_conditions": {
            "fu2017": {"pump_energy_eV": 2.48, "density_cm3": 1.04e19},
            "verkamp2021": {
                "pump_energy_eV": 3.10,
                "densities_cm3": [4.2e19, 9.1e19, 1.4e20],
            },
        },
        "parameter_provenance": [
            {
                "name": "LO energy",
                "source": "https://doi.org/10.1038/s41467-017-01360-3",
                "fit_to_Fu_Fig3": False,
                "fit_to_heldout_condition": False,
            }
        ],
        "mechanisms_tested": ["hot-phonon reabsorption", "Auger heating", "screening/polaron", "band filling"],
        "held_out_condition": held_out,
        "experimental_forward_model": {
            "Hedley2018_IRF_fwhm_fs": 244,
            "Verkamp2021_IRF_fwhm_fs": 100,
            "convolve_only_measured_observables": True,
        },
        "parameter_fit_conditions": [
            {"source": "Fu2017", "pump_energy_eV": 2.48, "density_cm3": 1.04e19}
        ],
    }
    if mutate == "missing_verkamp":
        del manifest["benchmark_conditions"]["verkamp2021"]
    if mutate == "wrong_pulse":
        manifest["standardized_sweep"]["intensity_fwhm_fs"] = 25
    if mutate == "wrong_instrument":
        manifest["experimental_forward_model"]["Hedley2018_IRF_fwhm_fs"] = 100
    (directory / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

    energy_path = directory / "predictions" / "carrier_energy.csv"
    energy_times = [0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, 2.0, 5.0, 10.0, 25.0, 50.0]
    if mutate == "constant_zero_three_rows":
        energy_times = [0.0, 1.0, 50.0]
    pumps = [2.41, 2.48, 3.10]
    densities = [1.0e16, 1.0e17, 1.0e18, 1.04e19, 4.2e19, 9.1e19, 1.4e20]
    conditions = [(pump, density) for pump in pumps for density in densities]
    if mutate == "missing_sweep_condition":
        conditions.pop()
    with energy_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "pump_energy_eV", "n0_cm3", "time_after_t0_ps", "electron_density_cm3", "hole_density_cm3",
            "electron_mean_kinetic_eV", "hole_mean_kinetic_eV",
            "electron_equilibrium_mean_kinetic_eV", "hole_equilibrium_mean_kinetic_eV",
            "lo_phonon_excess_eV",
        ])
        for pump, density in conditions:
            for i, time_ps in enumerate(energy_times):
                n_now = density * (2.718281828 ** (-time_ps / 10000.0))
                eq_e, eq_h = 0.02, 0.015
                electron_excess = 0.80 * (2.718281828 ** (-time_ps / 4.0))
                hole_excess = 0.50 * (2.718281828 ** (-time_ps / 0.8))
                phonon = 0.02 * (2.718281828 ** (-time_ps / 1.5))
                if mutate in {"constant_zero_trace", "zero_energy_early"} and time_ps <= 1.0:
                    electron_excess = hole_excess = 0.0
                if mutate == "constant_zero_trace":
                    electron_excess = hole_excess = phonon = 0.0
                electron_mean = eq_e + electron_excess
                hole_mean = eq_h + hole_excess
                if mutate == "negative_energy" and i == 5 and (pump, density) == conditions[0]:
                    electron_mean = -0.01
                writer.writerow([
                    pump, density, time_ps, n_now, n_now, electron_mean, hole_mean, eq_e, eq_h, phonon
                ])

    anchor_path = directory / "predictions" / "experimental_anchors.csv"
    if mutate != "missing_experimental_anchors":
        rows = [
            ["Hedley2018", 2.41, "unknown", "pl_rise_ps", 2.06, 0.120],
            ["Hedley2018", 2.41, "unknown", "pl_rise_ps", 1.77, 0.330],
            ["Hedley2018", 2.41, "unknown", "pl_rise_ps", 1.57, 0.655],
            ["Verkamp2021", 3.10, 4.2e19, "hole_temperature_K", 0.4, 900],
            ["Verkamp2021", 3.10, 4.2e19, "electron_temperature_K", 0.1, 1500],
            ["Verkamp2021", 3.10, 4.2e19, "electron_temperature_K", 1.0, 900],
            ["Verkamp2021", 3.10, 4.2e19, "electron_temperature_K", 3.0, 700],
            ["Verkamp2021", 3.10, 9.1e19, "hole_temperature_K", 0.1, 5000],
            ["Verkamp2021", 3.10, 9.1e19, "hole_temperature_K", 1.0, 1500],
            ["Verkamp2021", 3.10, 9.1e19, "hole_temperature_K", 1.5, 1700],
            ["Verkamp2021", 3.10, 9.1e19, "hole_temperature_K", 2.0, 1700],
            ["Verkamp2021", 3.10, 9.1e19, "hole_temperature_K", 3.0, 1700],
            ["Verkamp2021", 3.10, 9.1e19, "electron_temperature_K", 0.1, 1500],
            ["Verkamp2021", 3.10, 9.1e19, "electron_temperature_K", 1.0, 900],
            ["Verkamp2021", 3.10, 9.1e19, "electron_temperature_K", 3.0, 750],
            ["Verkamp2021", 3.10, 1.4e20, "hole_temperature_K", 0.1, 7000],
            ["Verkamp2021", 3.10, 1.4e20, "hole_temperature_K", 1.0, 3500],
            ["Verkamp2021", 3.10, 1.4e20, "hole_temperature_K", 3.0, 2800],
            ["Verkamp2021", 3.10, 1.4e20, "electron_temperature_K", 0.1, 1900],
            ["Verkamp2021", 3.10, 1.4e20, "electron_temperature_K", 1.0, 1000],
            ["Verkamp2021", 3.10, 1.4e20, "electron_temperature_K", 3.0, 800],
        ]
        hedley_grid = [1.52, 1.55, 1.57, 1.60, 1.63, 1.66, 1.69, 1.72, 1.75, 1.77, 1.80,
                       1.83, 1.86, 1.89, 1.92, 1.95, 1.98, 2.01, 2.04, 2.06, 2.10, 2.14]
        hedley_values = {row[4]: row[5] for row in rows if row[0] == "Hedley2018"}
        for energy in hedley_grid:
            if energy in hedley_values:
                continue
            if energy >= 1.95:
                value = 0.12
            elif energy >= 1.80:
                value = 0.30
            elif energy >= 1.70:
                value = 0.32
            elif energy >= 1.60:
                value = 0.55
            else:
                value = 0.65
            rows.append(["Hedley2018", 2.41, "unknown", "pl_rise_ps", energy, value])
        if mutate == "wrong_hedley_spectrum":
            rows[0][5] = 0.40
        if mutate == "wrong_verkamp_onset":
            rows[8][5] = 3000
        if mutate == "substitute_lo_lifetime":
            rows[8][5] = 0.3
        if mutate == "missing_hedley_spectrum":
            rows = [row for row in rows if row[0] != "Hedley2018" or row[4] in {2.06, 1.77, 1.57}]
        with anchor_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["benchmark", "pump_energy_eV", "density_cm3", "observable", "coordinate", "value"])
            writer.writerows(rows)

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
        assert result["carrier_energy"]["n_conditions"] == 21, result
        assert result["experimental_benchmarks"]["benchmark_pass"], result
        assert result["ta"]["hot_window_held_out_nrmse"] < 1e-12, result
        assert result["ta"]["early_0_1ps_held_out_nrmse"] < 1e-12, result
        assert result["ta"]["high_energy_tail_spectral_gradient_nrmse"] < 1e-12, result
        print("PASS: exact-reference calibration reaches benchmark_pass (mechanics only; no solution credit)")

        for mutation in (
            "wrong_time_unit", "negative_energy", "wrong_pulse", "wrong_instrument", "heldout_not_excluded",
            "missing_verkamp", "missing_sweep_condition",
        ):
            candidate = root / mutation
            write_submission(candidate, mutation)
            code, result = run_checker(candidate)
            assert code != 0 and result["verdict"] == "invalid", (mutation, result)
            print(f"PASS: red-team mutation {mutation} rejected as invalid")

        for mutation in ("arbitrary_heldout", "missing_experimental_anchors"):
            candidate = root / mutation
            write_submission(candidate, mutation)
            if mutation == "missing_experimental_anchors":
                (candidate / "predictions" / "experimental_anchors.csv").unlink(missing_ok=True)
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

        for mutation, failing_component in (
            ("wrong_hedley_spectrum", "hedley_pl_rise"),
            ("wrong_verkamp_onset", "verkamp_9.1e19_hole_onset"),
            ("substitute_lo_lifetime", "verkamp_9.1e19_hole_onset"),
        ):
            candidate = root / mutation
            write_submission(candidate, mutation)
            code, result = run_checker(candidate)
            assert code == 0 and result["verdict"] == "partial", (mutation, result)
            assert not result["experimental_benchmarks"]["benchmark_pass"], result
            assert result["experimental_benchmarks"]["components"][failing_component]["pass"] is False, result
            print(f"PASS: experimental benchmark mutation {mutation} fails {failing_component}")

        candidate = root / "missing_hedley_spectrum"
        write_submission(candidate, "missing_hedley_spectrum")
        code, result = run_checker(candidate)
        assert code != 0 and result["verdict"] == "invalid", result
        print("PASS: incomplete Hedley spectral prediction rejected as invalid")
    print("All checker calibration and red-team tests passed.")


if __name__ == "__main__":
    main()
