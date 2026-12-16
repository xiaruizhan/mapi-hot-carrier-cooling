# MAPbI₃ hot-carrier benchmark checker

Run with Python 3.9+ and the standard library:

```sh
python3 -I checker/check.py path/to/submission
python3 -I checker/tests/test_check.py
```

`benchmark_pass` means that the declared theoretical sweep, the required reported observables, and the finite Fu et al. TA subtask satisfy this checker. It is a reproducible numerical milestone, not proof of a mechanism or of the universal physical claim.

## Submission layout

```text
submission/
  manifest.json
  predictions/
    carrier_energy.csv
    experimental_anchors.csv
    ta.csv
```

### `manifest.json`

The manifest must declare the standardized reference setting exactly:

- room-temperature tetragonal MAPbI₃ at 300 K;
- one fixed SOC-inclusive dilute-limit dispersion, with electron energies measured from its CBM and hole energies from its VBM;
- the complete Cartesian sweep of pump energies 2.41, 2.48, 3.10 eV and densities $10^{16}$, $10^{17}$, $10^{18}$, $1.04\times10^{19}$, $4.2\times10^{19}$, $9.1\times10^{19}$, $1.4\times10^{20}\,\mathrm{cm}^{-3}$;
- a linearly polarized in-plane [100], 50 fs intensity-FWHM Gaussian pulse, with $t=0$ at its intensity maximum and $t_0=0.10$ ps;
- intrinsic, deconvolved trajectories for the energy asymmetry metrics;
- $n_{\rm ref}=10^{16}\,\mathrm{cm}^{-3}$ at every pump energy. The separate $10^{17}\,\mathrm{cm}^{-3}$ value is only the operational low-injection upper bound.

Declare the experimental forward responses separately: 244 fs FWHM for Hedley PL and approximately 100 fs FWHM for Verkamp XUV/optical comparisons. Convolution applies only when predicting an instrument-observed signal, never to $A_{\rm part}$ or $A_{\rm cool}$.

The held-out measurement is fixed at 3.10 eV and $9.1\times10^{19}\,\mathrm{cm}^{-3}$ in Verkamp et al. It must be excluded from all parameter fits. `parameter_fit_conditions` may list the measured Fu condition (2.48 eV, $1.04\times10^{19}\,\mathrm{cm}^{-3}$) and Verkamp conditions at $4.2\times10^{19}$ or $1.4\times10^{20}\,\mathrm{cm}^{-3}$; the onset condition cannot appear there. The checker can verify the declared metadata, but independent fit provenance remains reviewable evidence rather than something code can prove.

### `predictions/carrier_energy.csv`

Required columns:

```text
pump_energy_eV,n0_cm3,time_after_t0_ps,electron_density_cm3,hole_density_cm3,
electron_mean_kinetic_eV,hole_mean_kinetic_eV,
electron_equilibrium_mean_kinetic_eV,hole_equilibrium_mean_kinetic_eV,
lo_phonon_excess_eV
```

Supply every pump-density pair and intrinsic elapsed-time samples from 0 through 50 ps after $t_0$. The checker computes $H_s=\bar E_s-E_{s,\rm eq}$, then recomputes

$$A_{\rm part}=\ln[H_h(t_0)/H_e(t_0)],\qquad
\tau_s=\inf\{t-t_0:H_s(t)\le H_s(t_0)/e\},\qquad
A_{\rm cool}=\ln(\tau_e/\tau_h).$$

Crossings are linearly interpolated between samples. A missing crossing is returned as right-censored at 50 ps. Three-row, zeroed, frozen, nonpositive-initial, nonvarying, or density-mismatched traces are invalid. The checker cannot validate whether the reported equilibrium means were computed from a physically sound band dispersion; the dispersion, density of states, and Fermi-level solution must be documented with the answer.

### `predictions/experimental_anchors.csv`

Columns are exactly:

```text
benchmark,pump_energy_eV,density_cm3,observable,coordinate,value
```

For Hedley, use `benchmark=Hedley2018`, `density_cm3=unknown`, `observable=pl_rise_ps`, and emission energy (eV) as `coordinate`. Supply at least 15 distinct channels, all within 1.51–2.18 eV, with minimum energy $\le1.55$ eV and maximum energy $\ge2.10$ eV. The plotted-spectrum envelope is a task scoring convention, not a source confidence interval:

| Emission energy | Allowed predicted PL rise time |
|---|---:|
| $E\ge1.95$ eV | 0.07–0.30 ps |
| $1.80\le E<1.95$ eV | 0.10–0.40 ps |
| $1.70\le E<1.80$ eV | 0.18–0.45 ps |
| $1.60\le E<1.70$ eV | 0.25–0.85 ps |
| $1.51\le E<1.60$ eV | 0.45–0.95 ps |

The three published examples are scored separately: 0.120 ps at 2.06 eV, 0.330 ps at 1.77 eV, and 0.655 ps at 1.57 eV. Each must agree within $\max(0.050\,\mathrm{ps},0.20\times\text{reported value})$, and their rise times must have the order $\tau(2.06)<\tau(1.77)<\tau(1.57)$. Extract these predicted rise times only after forward convolution with Hedley’s 244 fs-FWHM Gaussian response. The data source does not report absolute carrier density; it is not equated with $n_{\rm ref}$.

For Verkamp, use `benchmark=Verkamp2021`, pump energy 3.10 eV, the reported density, `hole_temperature_K` or `electron_temperature_K`, time in ps as `coordinate`, and forward-convolved fitted temperature in K as `value`. Required target bands are:

| Density and observable | Time (ps) | Allowed $T$ (K) |
|---|---:|---:|
| $4.2\times10^{19}$, hole | 0.4 | $T_h\le1000$ (XUV detection floor) |
| $4.2\times10^{19}$, electron | 0.1, 1, 3 | 1000–2000; 600–1200; 500–1000 |
| $9.1\times10^{19}$, hole | 0.1, 1 | 3500–6000; 1200–2000 |
| $9.1\times10^{19}$, hole plateau | 1.5, 2, 3 | 1200–2200 at each time |
| $9.1\times10^{19}$, electron | 0.1, 1, 3 | 1000–2000; 600–1200; 500–1100 |
| $1.4\times10^{20}$, hole | 0.1, 1, 3 | 6000–8000; 2800–4200; 2300–3600 |
| $1.4\times10^{20}$, electron | 0.1, 1, 3 | 1500–2400; 700–1300; 600–1100 |

Times may align within 0.10 ps of the listed delay. The $9.1\times10^{19}\,\mathrm{cm}^{-3}$ hole plateau is the measured onset benchmark: the main text describes a fall from roughly 5000 K to 1500 K by 1 ps and a plateau, while Figure 3’s caption summarizes the bottleneck near 2000 K. The broad allowed band deliberately includes both descriptions; it is not a published error bar. The fitted LO-phonon lifetimes (0.3±0.1 ps for holes at the onset density; 0.5±0.1 ps for holes and 0.7±0.1 ps for electrons at $1.4\times10^{20}\,\mathrm{cm}^{-3}$) are not carrier cooling times and cannot fill these temperature fields.

The XUV Supporting Information is CC BY-NC 4.0. The checker stores no digitized Verkamp curve data; the quoted bands are task tolerances based on the published figure and prose. The Fu CSV retains its own CC BY-NC 4.0 license as described in `benchmarks/fu2017/ATTRIBUTION.md`.

### `predictions/ta.csv`

Supply `wavelength_nm,time_ps,deltaA` on every finite reference coordinate in the 0–50 ps subgrid. The checker uses one positive affine detector calibration fitted on training wavelengths, with every fifth wavelength held out. NRMSE is held-out RMSE divided by the population standard deviation of the corresponding held-out reference values. The separate limits are: 0–50 ps, 0.20; 0–1 ps, 0.20; high-energy tail, 0.25; high-energy tail in 0–1 ps, 0.25; adjacent-wavelength spectral gradients in the tail, 0.30; and held-out/train RMSE ratio, 1.5. The high-energy tail means probe energy $\ge E_g+0.20$ eV, or wavelength $\le688.8$ nm for $E_g=1.60$ eV. Every component must pass.

This wavelength split is only a within-condition interpolation/red-team check. It does not count as the density-generalization holdout; the Verkamp 3.10 eV, $9.1\times10^{19}\,\mathrm{cm}^{-3}$ condition is the cross-condition measurement holdout.

## Verdicts

- `invalid`: required files/fields/conditions are missing or malformed, a declared scope is wrong, or a physical trace sanity check fails.
- `partial`: valid package, but at least one TA, Hedley, or Verkamp numerical criterion misses its threshold.
- `benchmark_pass`: every declared finite benchmark component passes. This is not acceptance of the open problem or evidence that the candidate mechanism is correct.

The test harness includes exact-copy calibration plus attacks for arbitrary held-out metadata, a wrong pulse or response, missing sweep/benchmark conditions, all-zero and early-zeroed energy traces, early TA zeroing, a frozen high-energy tail, neighboring-wavelength smoothing, incorrect Hedley anchors, and failure to reproduce the 9.1e19 onset. Public benchmarks are transparent acceptance checks, not secret test data.
