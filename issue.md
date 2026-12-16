## Title

`[New problem] How does injection density reshape electron–hole asymmetry in hot-carrier cooling of MAPbI₃?`

## Field

Condensed matter physics — materials physics, ultrafast dynamics, and halide-perovskite optoelectronics.

## Statement

For three-dimensional methylammonium lead iodide (MAPbI₃), determine how electron–hole asymmetry in hot-carrier cooling changes with photocarrier density and pump photon energy. The common theoretical reference is room-temperature tetragonal MAPbI₃ at lattice temperature $T_L=300\,\mathrm{K}$, with an approximately 1.60 eV band edge. The target range is initial density $10^{16}$–$1.4\times10^{20}\,\mathrm{cm}^{-3}$ and pump photon energy 2.41–3.10 eV. Published anchors are Hedley et al. (2.41 eV), Fu et al. (2.48 eV, $1.04\times10^{19}\,\mathrm{cm}^{-3}$), and Verkamp et al. (3.10 eV, $4.2\times10^{19}$, $9.1\times10^{19}$, and $1.4\times10^{20}\,\mathrm{cm}^{-3}$). The publications use distinct samples and instruments; do not assume their samples are identical. Preserve uncertainty about phase or lattice temperature when a source does not report it. The tetragonal 300 K state defines the standardized theoretical setting.

For this problem, “low injection” is operationally defined as $n_0\le10^{17}\,\mathrm{cm}^{-3}$. This is a task boundary, not a carrier density reported by Hedley et al. The low-injection observable is the photon-energy-resolved ultrafast photoluminescence (PL) rise time at 2.41 eV excitation, reported over 1.51–2.18 eV emission and convolved with the experimental instrument response. The model must separately predict the electron and hole distributions underlying this joint PL signal. The density-dependent regime extends from $10^{18}$ to $1.4\times10^{20}\,\mathrm{cm}^{-3}$, with Fu and Verkamp providing separate high-density constraints.

Let $\bar E_s(t)$ be the mean kinetic energy above the corresponding band edge for carrier species $s=e,h$, and let $H_s(t)=\bar E_s(t)-E_{s,\mathrm{eq}}(n(t),T_L)$ be the excess above its equilibrium mean at the instantaneous carrier density and lattice temperature. Evaluate the initial energy partition after carrier thermalization at $t_0=0.10$ ps, including or consistently deconvolving the instrument response:

$$A_{\mathrm{part}}=\ln\!\left[\frac{\bar E_h(t_0)}{\bar E_e(t_0)}\right].$$

Separately define $\tau_s$ as the first time after $t_0$ for which $H_s(t)\le H_s(t_0)/e$, and define cooling-rate asymmetry as

$$A_{\mathrm{cool}}=\ln\!\left(\frac{\tau_e}{\tau_h}\right).$$

A positive $A_{\mathrm{part}}$ means holes initially carry more mean excess energy; a positive $A_{\mathrm{cool}}$ means holes cool faster. If an $1/e$ crossing is not reached by 50 ps, report a right-censored cooling time instead of extrapolating it. Compare each metric separately at a given density and pump energy with its low-injection value at the same pump energy. Use a preregistered 20% equivalence margin: an asymmetry is **persistent** if the high-density value has the same sign and magnitude at least $0.2|A_{\mathrm{low}}|$; **collapsed** if its magnitude is below $0.2|A_{\mathrm{low}}|$; and **reversed** if it has the opposite sign and magnitude at least $0.2|A_{\mathrm{low}}|$. Assign a category only if the full 95% uncertainty interval lies in that category. If the low-injection reference is statistically consistent with zero, or the interval crosses a category boundary, report “unresolved.” Apply this classification independently to initial partition and cooling rate so the two effects cannot be conflated. The 20% margin is an operational convention for this problem, not a literature-derived constant.

The physical question is whether these two asymmetries persist, collapse, or reverse as hot-phonon reabsorption, carrier–carrier scattering (including Auger heating), screening/polaron formation, and band filling become important.

A complete answer must provide a reproducible nonequilibrium theory that evolves separate electron and hole distributions and relevant nonequilibrium phonon populations. Constrain material parameters independently of target cooling traces and declare every fitted or imported parameter and its source. Predict, rather than merely fit, (i) electron and hole mean excess energies versus time and (ii) at least one measured optical or THz observable using the corresponding sample and instrument response. Compare controlled mechanism ablations and quantify uncertainty. A quantitatively supported negative result is acceptable if it shows that the available observables do not identify the competing mechanisms.

At minimum, reproduce the low-injection Hedley et al. PL-rise-time spectrum and provide a full predicted transient-absorption spectrum for the public Fu et al. MAPbI₃ protocol (2.48 eV excitation; initial density approximately $10.4\times10^{18}\,\mathrm{cm}^{-3}$). Also confront the carrier-resolved Verkamp et al. constraints: at 400 nm and $4.2\times10^{19}\,\mathrm{cm}^{-3}$, the hole temperature falls below 1000 K within 400 fs; at 400 nm and $1.4\times10^{20}\,\mathrm{cm}^{-3}$, both carrier species show a hot-phonon bottleneck. Verkamp et al. report fitted LO-phonon lifetimes of $0.5\pm0.1$ ps for holes and $0.7\pm0.1$ ps for electrons at the latter density. A density-dependence claim must include at least one condition not used to determine model parameters. Preserve the sample-specific protocol for every comparison.

The question is open at the level of a parameter-independent, carrier-resolved, cross-condition predictive theory. It does not assume that hot-phonon bottleneck dominates in every sample, nor claim that prior work has not modeled individual mechanisms.

## Best known result

Hedley et al. combined ultrafast photoluminescence and non-adiabatic quantum dynamics for MAPbI₃ and reported hole cooling on a 100–500 fs scale and electron cooling on a 1–10 ps scale. Their measured energy-resolved PL rise times span 1.51–2.18 eV under 2.41 eV excitation; assigning the components to separate carriers also uses their dynamics calculations.

Verkamp et al. provide the closest carrier-resolved high-density MAPbI₃ measurement. Femtosecond XUV absorption (44–58 eV) combined with optical transient absorption at 400 nm (3.10 eV) showed an initial hole temperature about 3.5 times the electron temperature. At $4.2\times10^{19}\,\mathrm{cm}^{-3}$, holes cool below the approximately 1000 K XUV temperature-detection limit within 400 fs while electrons remain bottlenecked. At $1.4\times10^{20}\,\mathrm{cm}^{-3}$, both carrier species show a hot-phonon bottleneck; fitted LO-phonon lifetimes are $0.5\pm0.1$ ps (holes) and $0.7\pm0.1$ ps (electrons). These results show that initial energy partition and later cooling rates are distinct observables and must be benchmarked separately.

Fu et al. measured fluence-dependent MAPbI₃ transient absorption and modeled hot-phonon bottleneck and Auger-heating contributions; their analysis estimates an LO-phonon lifetime of $0.6\pm0.1$ ps. Faber et al. later used ensemble Monte Carlo to study competition between carrier–phonon and carrier–carrier scattering in a single-LO-mode Fröhlich model. Together these studies establish important regimes and mechanisms, but do not settle how carrier-resolved asymmetry changes across density and pump energy in a theory whose parameters are independently constrained and whose predictions are checked across observables.

The 2023 *Chemical Reviews* survey states that the origin of slow cooling remains disputed and that the high-density hot-phonon response of electrons versus holes is unclear; Zhang et al. (2025) also reviews remaining gaps in hot-carrier relaxation. See the [source notes](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/0f49b062dd93f33cf2a0158974a45ff6a828eba3/sources.md) for exact citations and claim scope.

## Why it matters

Hot-carrier cooling controls how quickly photoexcitation energy is transferred to the lattice and limits proposed hot-carrier photovoltaic schemes ([Fu et al., 2023](https://doi.org/10.1021/acs.chemrev.2c00843); [Zhang et al., 2025](https://doi.org/10.1039/D4CP04400B)). Separating electron, hole, and phonon dynamics is necessary to distinguish genuine cooling from a long-lived optical signal caused by filling, screening, or spatial transport ([Hedley et al., 2018](https://doi.org/10.1038/s41598-018-26207-9); [Pasanen et al., 2026](https://doi.org/10.1021/acsenergylett.6c01471)).

## How an answer can be checked

The [materials repository](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/0f49b062dd93f33cf2a0158974a45ff6a828eba3) contains a runnable Python checker and an attributed subset of the public Fu et al. 2017 MAPbI₃ transient-absorption data. A submission supplies a manifest, separate electron/hole/LO-phonon excess-energy traces spanning 0–50 ps, and predicted ΔA only on the finite 0–50 ps reference subgrid. The checker fits one global affine detector calibration using training wavelengths in that window, then independently scores held-out wavelengths over 0–50 ps, 0–1 ps, and the high-energy tail above $E_g+0.20$ eV ($\lambda\le688.8$ nm for $E_g=1.60$ eV). It also compares adjacent-wavelength spectral gradients to penalize smoothing. `benchmark_pass` requires every preregistered subscore to meet its own threshold; negative and later-than-50 ps points are not part of the required prediction grid. Trace checks reject zero or constant carrier-energy rows and traces with a zeroed 0–1 ps window. Calibration and red-team tests cover early-window zeroing, a frozen high-energy tail, and approximately 1.13 nm neighboring-wavelength smoothing. The Verkamp constraints are required as a separate carrier-resolved benchmark in the written solution; this checker does not automatically score the XUV spectra. Dataset licensing and provenance are documented in the [attribution file](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/0f49b062dd93f33cf2a0158974a45ff6a828eba3/benchmarks/fu2017/ATTRIBUTION.md).

The checker is a numerical subtask: it tests consistency with one Fu et al. high-density TA map, the carrier-energy trace schema, and the reported low-injection time-scale range. It is not a proof of a microscopic explanation and does not replace expert review of parameter independence, conservation, uncertainty, mechanism ablations, the separate Verkamp comparison, or prediction of a held-out fluence/pump condition.

## Sources

1. J. Fu et al., “Carriers, Quasi-particles, and Collective Excitations in Halide Perovskites,” *Chemical Reviews* **123**, 8154–8231 (2023), https://doi.org/10.1021/acs.chemrev.2c00843. Review; identifies disputed slow cooling and unclear high-density electron/hole response to hot phonons.
2. W. Zhang et al., “Advances in hot carrier relaxation dynamics of perovskites with ultrafast time-resolved detection,” *Physical Chemistry Chemical Physics* **27**, 7485–7501 (2025), https://doi.org/10.1039/D4CP04400B. Review of remaining gaps in perovskite hot-carrier relaxation.
3. G. Man, “Towards a single-junction non-concentrator metal halide perovskite hot carrier solar cell: review of current gaps and opportunities in understanding slow hot carrier cooling,” arXiv:2601.16310 (2026), https://arxiv.org/abs/2601.16310. Review preprint; not peer reviewed at retrieval.
4. G. J. Hedley et al., “Hot-Hole Cooling Controls the Initial Ultrafast Relaxation in Methylammonium Lead Iodide Perovskite,” *Scientific Reports* **8**, 8115 (2018), https://doi.org/10.1038/s41598-018-26207-9. Energy-resolved ultrafast PL plus non-adiabatic quantum dynamics; low-fluence baseline and PL-rise-time observable.
5. M. A. Verkamp, J. Leveillee, A. Sharma, M.-F. Lin, A. Schleife, and J. Vura-Weis, “Carrier-Specific Hot Phonon Bottleneck in CH₃NH₃PbI₃ Revealed by Femtosecond XUV Absorption,” *Journal of the American Chemical Society* **143**(48), 20176–20182 (2021), https://doi.org/10.1021/jacs.1c07817. Carrier-resolved XUV+optical transient-absorption experiment and quantitative benchmarks at $4.2\times10^{19}$ and $1.4\times10^{20}\,\mathrm{cm}^{-3}$.
6. J. Fu et al., “Hot carrier cooling mechanisms in halide perovskites,” *Nature Communications* **8**, 2056 (2017), https://doi.org/10.1038/s41467-017-01360-3. Fluence-dependent MAPbI₃ transient-absorption study and mechanistic model.
7. J. Fu et al., *Replication Data for: Hot Carrier Cooling Mechanisms in Halide Perovskites*, DR-NTU (Data), https://doi.org/10.21979/N9/VJGWT3. Dataset license: CC BY-NC 4.0. The checker uses one unchanged CSV extracted from “Figure 3.rar”; see the [data attribution](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/0f49b062dd93f33cf2a0158974a45ff6a828eba3/benchmarks/fu2017/ATTRIBUTION.md).
8. T. Faber, L. Filipovic, and L. J. A. Koster, “The Hot Phonon Bottleneck Effect in Metal Halide Perovskites,” *The Journal of Physical Chemistry Letters* **15**, 12601–12607 (2024), https://doi.org/10.1021/acs.jpclett.4c03133. Numerical method and mechanism baseline.
9. A. Burgos-Caminal et al., “Hot Carrier Mobility Dynamics Unravel Competing Subpicosecond Processes in Lead Halide Perovskites,” *The Journal of Physical Chemistry C* **125**, 98–106 (2021), https://doi.org/10.1021/acs.jpcc.0c08492. THz mobility study; its signal is a transport observable, not a direct carrier-temperature measurement. Associated CC BY 4.0 data: https://doi.org/10.5281/zenodo.4620859.
10. H. P. Pasanen et al., “Busting the Hot-Phonon Bottleneck and Other Myths in Perovskite Photovoltaics,” *ACS Energy Letters* **11**, 5715–5720 (2026), https://doi.org/10.1021/acsenergylett.6c01471. Critical alternative interpretation in a different mixed-halide composition; cited to guard against assuming the bottleneck mechanism.

## Materials

https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/0f49b062dd93f33cf2a0158974a45ff6a828eba3

## Tools used

OpenAI Codex; Python 3 standard library; GitHub; OpenRSI Physics Commons issue template and contributor instructions. AI assistance is disclosed in `trace/trajectory.md`.

## AI trajectory

See the [redacted preparation log](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/0f49b062dd93f33cf2a0158974a45ff6a828eba3/trace/trajectory.md). This is a dated and ordered work log; a complete raw Codex session export is not attached.

## Contributors

Xiarui Zhan | Peking University | | xiaruizhan | proposer

## Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

## Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
