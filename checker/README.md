# OpenRSI answer checker (provisional)

This checker provides a reproducible numerical contract for the submitted model. It checks answer structure and basic physical constraints, then scores the predicted TA map on a fixed benchmark from Fu et al. (2017). It does **not** prove that the mechanism is correct. Parameter independence, conservation laws, uncertainty estimates, mechanism ablations, and genuine prediction of a new fluence/pump condition remain subject to expert review.

## Runtime

Python 3.9+; standard library only.

## Submission format

The supplied directory must contain:

```text
submission/
  manifest.json
  predictions/
    carrier_energy.csv
    ta.csv
```

`manifest.json` must include:

```json
{
  "material": "MAPbI3",
  "parameter_provenance": [
    {"name": "example", "source": "DOI or URL", "fit_to_Fu_Fig3": false}
  ],
  "mechanisms_tested": ["hot-phonon reabsorption", "Auger heating", "screening/polaron", "band filling"],
  "hedley_2018_reference": {"electron_tau_ps": 3.0, "hole_tau_ps": 0.3},
  "held_out_condition": {"pump_energy_eV": 2.7, "density_cm3": 2e18}
}
```

The listed example times are illustrative values inside the reported ranges, not target values. For the Hedley reference, the electron time must be in 1–10 ps and the hole time in 0.1–0.5 ps. Each row in `carrier_energy.csv` has `time_ps,electron_excess_eV,hole_excess_eV,lo_phonon_excess_eV`; times must increase, and excess energies/occupancy proxy values must be finite and nonnegative. The two carrier species have separate columns.

`ta.csv` has exactly `wavelength_nm,time_ps,deltaA` and one finite prediction for each finite point in the reference matrix. Coordinates are matched to (10^{-5}) in their stated units. The validation split holds out every fifth wavelength row; one affine detector calibration (slope and offset) is fitted on the remaining wavelengths and applied unchanged to the held-out rows.

## Verdict and score

- `invalid`: schema, grid, known-limit, provenance, or nonnegative-energy checks fail.
- `partial`: the answer is structurally valid but does not meet the numerical calibration threshold.
- `benchmark_pass`: held-out wavelength NRMSE (le 0.20) of the held-out reference standard deviation, and held-out RMSE is at most 1.5 times training RMSE.

The reported benchmark score is `max(0, 100 * (1 - NRMSE / 0.20))`. A `benchmark_pass` is a subtask milestone only, not acceptance of the full open problem or evidence that a proposed mechanism is true. The raw benchmark is public, so this is an open validation split, not a secret blind set.

The 0.20 and 1.5 thresholds are preregistered operational thresholds for this one observable; the checker prints all underlying values so the project can revisit them if expert review finds the error scale inadequate. The data file is under CC BY-NC 4.0; see `benchmarks/fu2017/ATTRIBUTION.md`.

## Run

```sh
python3 -I checker/check.py path/to/submission
python3 -I checker/tests/test_check.py
```

The test script creates a temporary calibration submission (copying the public reference values) and adversarial submissions. The exact-copy calibration is only a harness test and receives no solution credit.
