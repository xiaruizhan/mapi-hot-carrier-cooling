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
        "parameter_provenance": [
            {"name": "LO energy", "source": "https://doi.org/10.1038/s41467-017-01360-3", "fit_to_Fu_Fig3": False}
        ],
        "mechanisms_tested": ["hot-phonon reabsorption", "Auger heating", "screening/polaron", "band filling"],
        "hedley_2018_reference": {"electron_tau_ps": 3.0, "hole_tau_ps": 0.3},
        "held_out_condition": {"pump_energy_eV": 2.7, "density_cm3": 2.0e18},
    }
    if mutate == "bad_tau":
        manifest["hedley_2018_reference"]["electron_tau_ps"] = 30.0
    (directory / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

    energy_path = directory / "predictions" / "carrier_energy.csv"
    with energy_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["time_ps", "electron_excess_eV", "hole_excess_eV", "lo_phonon_excess_eV"])
        for i in range(11):
            electron = 0.8 * (0.7 ** i)
            hole = 0.5 * (0.3 ** i)
            if mutate == "negative_energy" and i == 5:
                electron = -0.01
            writer.writerow([i * 0.1, electron, hole, 0.02 * (0.8 ** i)])

    ta_path = directory / "predictions" / "ta.csv"
    with ta_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["wavelength_nm", "time_ps", "deltaA"])
        for wavelength, time_ps, value in reference_rows():
            if mutate == "wrong_time_unit":
                time_ps *= 1000.0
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
        assert result["ta"]["held_out_nrmse"] < 1e-12, result
        print("PASS: exact-reference calibration reaches benchmark_pass (mechanics only; no solution credit)")

        for mutation in ("wrong_time_unit", "negative_energy", "bad_tau"):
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
    print("All checker calibration and red-team tests passed.")


if __name__ == "__main__":
    main()
