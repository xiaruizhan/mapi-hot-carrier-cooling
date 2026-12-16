# OpenRSI answer checker (provisional)

The checker defines a reproducible numerical subtask for the MAPbI₃ hot-carrier-cooling problem. It validates the answer package, carrier-energy traces, known low-injection time-scale range, benchmark-condition metadata, and predicted Fu et al. transient-absorption (TA) map. It does not prove a microscopic mechanism. Parameter independence, energy conservation, uncertainty estimates, mechanism ablations, the separate Hedley PL and Verkamp carrier-resolved comparisons, and generalization to a held-out condition remain subject to expert review.

## Runtime

Python 3.9+; standard library only.

## Submission format

```text
submission/
  manifest.json
  predictions/
    carrier_energy.csv
    ta.csv
```

`manifest.json` declares the shared problem definition and conditions:

```json
{
  "material": "MAPbI3",
  "reference_setting": {"phase": "tetragonal", "lattice_temperature_K": 300},
  "low_injection_benchmark": {
    "density_upper_bound_cm3": 1e17,
    "pump_energy_eV": 2.41,
    "observable": "energy-resolved PL rise time"
  },
  "benchmark_conditions": {
    "fu2017": {"pump_energy_eV": 2.48, "density_cm3": 1.04e19},
    "verkamp2021": {
      "pump_energy_eV": 3.10,
      "densities_cm3": [4.2e19, 9.1e19, 1.4e20]
    }
  },
  "parameter_provenance": [
    {"name": "example", "source": "DOI or URL", "fit_to_Fu_Fig3": false}
  ],
  "mechanisms_tested": ["hot-phonon reabsorption", "Auger heating", "screening/polaron", "band filling"],
  "hedley_2018_reference": {"electron_tau_ps": 3.0, "hole_tau_ps": 0.3},
  "held_out_condition": {"pump_energy_eV": 2.7, "density_cm3": 2e18}
}
```

The low-injection upper bound of 1e17 cm⁻³ is an operational task definition. Hedley et al. do not report an absolute density that establishes this cutoff. Their paper reports the energy-resolved PL-rise-time observable and low-fluence cooling scales; the checker only validates the reported time ranges (electron 1–10 ps; hole 0.1–0.5 ps). Verkamp et al. are a separate mandatory carrier-resolved benchmark: 400 nm excitation, density points 4.2e19, 9.1e19, and 1.4e20 cm⁻³, including the reported sub-1000 K hole cooling by 400 fs at 4.2e19 cm⁻³ and a bottleneck for both carriers at 1.4e20 cm⁻³. Those XUV/optical carrier-temperature observations are required in the written answer but are not automatically fitted by this Fu-TA checker because the paper's raw XUV maps are not included in this package.

`predictions/carrier_energy.csv` has columns `time_ps,electron_excess_eV,hole_excess_eV,lo_phonon_excess_eV`. Its time grid must start between 0 and 0.1 ps, include at least five samples from 0–1 ps, contain at least ten rows, and extend through 50 ps. Electron and hole excess energies must each be positive initially, remain positive at five or more early samples, and vary by more than 0.005 eV over 0–50 ps. These checks reject empty/zero or frozen traces; they are structural sanity checks, not a substitute for a kinetic-equation or conservation audit.

`predictions/ta.csv` has exactly `wavelength_nm,time_ps,deltaA` and one finite value for each finite coordinate in the 0–50 ps reference subgrid. Negative-delay and later-than-50 ps coordinates are not required or scored. Coordinates are matched to 1e-5 in their stated units. Every fifth wavelength column in the scored subgrid is held out. One positive global affine detector calibration is fitted on training wavelengths using only reference points from 0–50 ps and then applied unchanged.

## TA scoring

The reference CSV spans −5.29658 to 5254.22 ps. The scoring window is 0–50 ps; 394 of 677 delay columns (58.2%) lie after 50 ps, so late-time points cannot dilute cooling errors. Negative-time points are excluded.

The checker reports separate held-out normalized errors and requires all to pass:

| Component | Definition | Maximum NRMSE |
| --- | --- | ---: |
| Cooling window | all wavelengths, 0–50 ps | 0.20 |
| Initial cooling | all wavelengths, 0–1 ps | 0.20 |
| High-energy tail | probe energy ≥ Eg + 0.20 eV (Eg = 1.60 eV; λ ≤ 688.8 nm), 0–50 ps | 0.25 |
| Early high-energy tail | same wavelengths, 0–1 ps | 0.25 |
| Spectral structure | held-out adjacent-wavelength ΔA gradients in the high-energy tail, 0–50 ps | 0.30 |

In addition, held-out RMSE must be no more than 1.5 times training RMSE. For spectral gradients, neighboring wavelengths must be within 1.2 nm. This detects the approximately 1.13 nm adjacent-wavelength smoothing attack on the deposited grid. `benchmark_pass` is true only if every component meets its own limit; the reported score is the lowest component score, `max(0, 100 × (1 − metric/limit))`. The dataset is public, so this is a transparent benchmark, not a secret blind test.

## Verdict

- `invalid`: schema, physical setting, condition metadata, grid, known-limit, provenance, or carrier-energy trace checks fail.
- `partial`: package is structurally valid, but at least one independent TA component misses its threshold.
- `benchmark_pass`: all carrier-energy and TA subtask checks pass. This is not acceptance of the open problem or proof that a proposed mechanism is correct.

## Run

```sh
python3 -I checker/check.py path/to/submission
python3 -I checker/tests/test_check.py
```

The tests use an exact-copy calibration fixture (which earns no solution credit) and red-team cases for wrong time units, negative carrier energy, out-of-range low-injection times, missing Verkamp metadata, missing data, three all-zero energy rows, a padded constant-zero trace, a zeroed 0–1 ps energy trace, a zeroed 0–1 ps TA map, a frozen high-energy tail, and adjacent-wavelength smoothing. The Fu data license is CC BY-NC 4.0; see `benchmarks/fu2017/ATTRIBUTION.md`.
