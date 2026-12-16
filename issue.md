## Title

`[New problem] How does injection density reshape electron–hole asymmetry in hot-carrier cooling of MAPbI₃?`

## Field

Condensed matter physics — materials physics, ultrafast dynamics, and halide-perovskite optoelectronics.

## Statement

For three-dimensional methylammonium lead iodide (MAPbI₃), determine how electron–hole asymmetry in hot-carrier cooling changes with photocarrier density and pump photon energy. The standardized theory uses room-temperature tetragonal MAPbI₃ at $T_L=300\,\mathrm{K}$ and a fixed spin–orbit-coupled (SOC) dilute-limit band dispersion with an approximately 1.60 eV gap. The full domain is $n_0=10^{16}$–$1.4\times10^{20}\,\mathrm{cm}^{-3}$ and $E_p=2.41$–3.10 eV. Mandatory experimental anchors are Hedley et al. (2.41 eV), Fu et al. (2.48 eV, $1.04\times10^{19}\,\mathrm{cm}^{-3}$), and Verkamp et al. (3.10 eV, $4.2\times10^{19}$, $9.1\times10^{19}$, and $1.4\times10^{20}\,\mathrm{cm}^{-3}$). Their samples and instruments differ; do not treat them as a single sample or assign an unreported experimental phase, lattice temperature, or absolute density.

The standardized minimum sweep is the Cartesian product
$$E_p\in\{2.41,2.48,3.10\}\,\mathrm{eV},\quad n_0\in\{10^{16},10^{17},10^{18},1.04\times10^{19},4.2\times10^{19},9.1\times10^{19},1.4\times10^{20}\}\,\mathrm{cm}^{-3}.$$
Here $n_0=n_e(t_0)=n_h(t_0)$ is the electron–hole pair density at $t_0$. At every pump energy, define the unique low-injection reference as $n_{\mathrm{ref}}=10^{16}\,\mathrm{cm}^{-3}$. The bound $n_0\le10^{17}\,\mathrm{cm}^{-3}$ remains only the operational label “low injection”; it is not the denominator/reference for $A_{\mathrm{low}}$, and it is not a density measured by Hedley et al. For all standardized runs use a linearly polarized in-plane [100] pump with Gaussian intensity envelope
$$I(t)=I_0\exp\!\left[-4\ln2\left(\frac{t}{50\,\mathrm{fs}}\right)^2\right],$$
so the intensity FWHM is 50 fs. Set $t=0$ at the pump-intensity maximum, tune $I_0$ to the required pair density at $t_0=0.10$ ps, and provide intrinsic trajectories with no instrument-response convolution. The 3-by-7 grid is the minimum common scoring grid; the answer must also define and report its theory over the full continuous rectangle $2.41\le E_p\le3.10$ eV and $10^{16}\le n_0\le1.4\times10^{20}\,\mathrm{cm}^{-3}$, including uncertainty and numerical-resolution evidence between grid points.

Use one fixed SOC-inclusive 300 K tetragonal reference dispersion for every density and pump energy. Let $E_c$ and $E_v$ be its CBM and VBM. For electron occupations $f_{c\mathbf k}$ and hole occupations $1-f_{v\mathbf k}$, define kinetic energies relative to those fixed edges:
$$\bar E_e=\frac{\sum_{c\mathbf k}f_{c\mathbf k}(\epsilon_{c\mathbf k}-E_c)}{\sum_{c\mathbf k}f_{c\mathbf k}},\qquad
\bar E_h=\frac{\sum_{v\mathbf k}(1-f_{v\mathbf k})(E_v-\epsilon_{v\mathbf k})}{\sum_{v\mathbf k}(1-f_{v\mathbf k})}.$$
Compute $E_{s,\mathrm{eq}}(n,T_L)$ from Fermi–Dirac occupations in the same fixed dispersion, at the same instantaneous species density and $T_L=300$ K; solve the quasi-Fermi level for that density. Keep any density-dependent band-gap renormalization as a separately reported optical effect; it does not move the kinetic-energy reference edges. Then set $H_s(t)=\bar E_s(t)-E_{s,\mathrm{eq}}(n_s(t),T_L)$.

The **initial excess-energy partition** is defined when $H_e(t_0)>0$ and $H_h(t_0)>0$:
$$A_{\mathrm{part}}(E_p,n_0)=\ln\!\left[\frac{H_h(t_0)}{H_e(t_0)}\right],$$
not a ratio of total mean kinetic energies; this removes the nonzero Fermi-degenerate baseline at high density. A positive value means holes carry more initial mean excess kinetic energy. Define $t_{s,\mathrm{cross}}$ as the first crossing of $H_s(t)\le H_s(t_0)/e$ after $t_0$, linearly interpolated between intrinsic trace samples, and define elapsed cooling time $\tau_s=t_{s,\mathrm{cross}}-t_0$. Then
$$A_{\mathrm{cool}}(E_p,n_0)=\ln\!\left(\frac{\tau_e}{\tau_h}\right).$$
A positive $A_{\mathrm{cool}}$ means holes cool faster. If a crossing is absent over the first 50 ps after $t_0$, report $\tau_s>50$ ps as right-censored and do not extrapolate or assign an uncensored $A_{\mathrm{cool}}$.

If either $H_s(t_0)\le0$, $A_{\mathrm{part}}$ is undefined and that metric is reported as unresolved; do not take the logarithm of a nonpositive ratio.

At each fixed $E_p$ and target density $n_0>n_{\mathrm{ref}}$, classify the two metrics separately. For $m\in\{\mathrm{part},\mathrm{cool}\}$, write $a_m=A_m(E_p,n_{\mathrm{ref}})$ and $b_m=A_m(E_p,n_0)$, and report a joint 95% uncertainty region $\mathcal C^{(m)}_{95}\subset\mathbb R^2$ for $(a_m,b_m)$ using a stated method that preserves their covariance. “Persistent” means $ab>0$ and $|b|\ge0.2|a|$ for every $(a,b)\in\mathcal C^{(m)}_{95}$; “reversed” means $ab<0$ and $|b|\ge0.2|a|$ everywhere; “collapsed” means $|b|<0.2|a|$ everywhere. Any region touching or crossing these boundaries, any low-reference projection containing zero, or any right-censored cooling time yields “unresolved.” These rules apply independently to the energy-partition metric and the cooling-time metric. The 20% equivalence margin is a task convention, not a literature-derived constant.

The physical question is whether these two asymmetries persist, collapse, or reverse as hot-phonon reabsorption, carrier–carrier scattering (including Auger heating), screening/polaron formation, and band filling become important.

A complete answer must provide a reproducible nonequilibrium theory that evolves separate electron and hole distributions and relevant nonequilibrium phonon populations. Constrain material parameters independently of target cooling traces and declare every fitted or imported parameter and its source. Predict, rather than merely fit, (i) electron and hole mean excess energies versus time and (ii) at least one measured optical or THz observable using the corresponding sample and instrument response. Compare controlled mechanism ablations and quantify uncertainty. A quantitatively supported negative result is acceptable if it shows that the available observables do not identify the competing mechanisms.

At minimum, predict the Hedley et al. energy-resolved PL rise-time spectrum at 2.41 eV and compare after forward convolution with that experiment’s 244 fs-FWHM Gaussian instrument response; do not assign Hedley’s unreported absolute density to $n_{\mathrm{ref}}$. The three reported anchors are 0.120 ps at 2.06 eV, 0.330 ps at 1.77 eV, and 0.655 ps at 1.57 eV. Each prediction must lie within $\max(0.050\,\mathrm{ps},0.20\,\tau_{\mathrm{reported}})$ of its anchor, and the three predicted times must satisfy $\tau(2.06)<\tau(1.77)<\tau(1.57)$. Also report at least 15 distinct emission channels, all within 1.51–2.18 eV, with minimum energy $\le1.55$ eV and maximum energy $\ge2.10$ eV; every predicted rise time must lie inside this explicit task envelope:

| Emission energy | Allowed predicted PL rise time |
|---|---:|
| $E\ge1.95$ eV | 0.07–0.30 ps |
| $1.80\le E<1.95$ eV | 0.10–0.40 ps |
| $1.70\le E<1.80$ eV | 0.18–0.45 ps |
| $1.60\le E<1.70$ eV | 0.25–0.85 ps |
| $1.51\le E<1.60$ eV | 0.45–0.95 ps |

These are operational scoring bands, not published measurement uncertainties.

Also predict and compare the Verkamp et al. 3.10 eV carrier-resolved curves after forward application of the approximately 100 fs-FWHM instrument response. Require predictions within 0.10 ps of each listed delay and within these task temperature bands:

| Density and carrier | Time (ps) | Allowed temperature (K) |
|---|---:|---:|
| $4.2\times10^{19}\,\mathrm{cm}^{-3}$, hole | 0.4 | $T_h\le1000$ (XUV detection floor) |
| $4.2\times10^{19}\,\mathrm{cm}^{-3}$, electron | 0.1, 1, 3 | 1000–2000; 600–1200; 500–1000 |
| $9.1\times10^{19}\,\mathrm{cm}^{-3}$, hole | 0.1, 1 | 3500–6000; 1200–2000 |
| $9.1\times10^{19}\,\mathrm{cm}^{-3}$, hole plateau | 1.5, 2, 3 | 1200–2200 at each time |
| $9.1\times10^{19}\,\mathrm{cm}^{-3}$, electron | 0.1, 1, 3 | 1000–2000; 600–1200; 500–1100 |
| $1.4\times10^{20}\,\mathrm{cm}^{-3}$, hole | 0.1, 1, 3 | 6000–8000; 2800–4200; 2300–3600 |
| $1.4\times10^{20}\,\mathrm{cm}^{-3}$, electron | 0.1, 1, 3 | 1500–2400; 700–1300; 600–1100 |

The $9.1\times10^{19}\,\mathrm{cm}^{-3}$ condition is the required measured onset curve and cross-density holdout, including the hole-specific XUV and corrected electron optical-transient-absorption curves. The broad hole-plateau band includes the main-text description near 1500 K and the figure-caption description near 2000 K. All bands are task tolerances based on the published prose/figure, not claimed experimental confidence intervals. The separately fitted LO-phonon lifetimes (0.3±0.1 ps for holes at $9.1\times10^{19}\,\mathrm{cm}^{-3}$; 0.5±0.1 ps for holes and 0.7±0.1 ps for electrons at $1.4\times10^{20}\,\mathrm{cm}^{-3}$) are model-fit parameters, not carrier cooling times $\tau_s$, and cannot substitute for the temperature curves.

Provide a full predicted transient-absorption spectrum for the public Fu et al. MAPbI₃ protocol (2.48 eV excitation; initial density approximately $10.4\times10^{18}\,\mathrm{cm}^{-3}$). For a true cross-condition test, hold out the entire measured Verkamp condition at 3.10 eV and $9.1\times10^{19}\,\mathrm{cm}^{-3}$ from parameter fitting and score its hole-specific XUV and corrected electron optical-transient-absorption curves. Wavelength holdout within the Fu spectrum is only a within-condition interpolation check and does not count as density generalization. Declare every parameter and fitting condition, compare controlled mechanism ablations, and quantify uncertainty. Preserve each paper’s sample and instrument protocol. A quantitatively supported negative result is acceptable if it shows that the available observables do not identify the competing mechanisms.

The question is open at the level of a parameter-independent, carrier-resolved, cross-condition predictive theory. It does not assume that hot-phonon bottleneck dominates in every sample, nor claim that prior work has not modeled individual mechanisms.

## Best known result

Hedley et al. combined ultrafast photoluminescence and non-adiabatic quantum dynamics for MAPbI₃ and reported hole cooling on a 100–500 fs scale and electron cooling on a 1–10 ps scale. Their measured energy-resolved PL rise times span 1.51–2.18 eV under 2.41 eV excitation; assigning the components to separate carriers also uses their dynamics calculations.

Verkamp et al. provide the closest carrier-resolved high-density MAPbI₃ measurement. Femtosecond XUV absorption (44–58 eV) combined with optical transient absorption at 400 nm (3.10 eV) showed an initial hole temperature about 3.5 times the electron temperature; this temperature ratio is not the excess-energy ratio $A_{\mathrm{part}}$. At $4.2\times10^{19}\,\mathrm{cm}^{-3}$, holes cool below the approximately 1000 K XUV detection limit within 400 fs while electrons remain bottlenecked. At the measured intermediate density $9.1\times10^{19}\,\mathrm{cm}^{-3}$, the hole curve falls from roughly 5000 K to about 1500 K in 1 ps and then plateaus (the figure caption describes the bottleneck as about 2000 K); this is the hole-bottleneck onset condition. At $1.4\times10^{20}\,\mathrm{cm}^{-3}$, both carriers show a hot-phonon bottleneck. The fitted LO-phonon lifetimes (0.3±0.1 ps for holes at the intermediate density; 0.5±0.1 ps for holes and 0.7±0.1 ps for electrons at the highest density) are model parameters, not measured carrier cooling times $\tau_s$.

Fu et al. measured fluence-dependent MAPbI₃ transient absorption and modeled hot-phonon bottleneck and Auger-heating contributions; their analysis estimates an LO-phonon lifetime of $0.6\pm0.1$ ps. Faber et al. later used ensemble Monte Carlo to study competition between carrier–phonon and carrier–carrier scattering in a single-LO-mode Fröhlich model. Together these studies establish important regimes and mechanisms, but do not settle how carrier-resolved asymmetry changes across density and pump energy in a theory whose parameters are independently constrained and whose predictions are checked across observables.

The 2023 *Chemical Reviews* survey states that the origin of slow cooling remains disputed and that the high-density hot-phonon response of electrons versus holes is unclear; Zhang et al. (2025) also reviews remaining gaps in hot-carrier relaxation. See the [source notes](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/c755c4c61af968fbe9cf6492cb8618d1728cf1c1/sources.md) for exact citations and claim scope.

## Why it matters

Hot-carrier cooling controls how quickly photoexcitation energy is transferred to the lattice and limits proposed hot-carrier photovoltaic schemes ([Fu et al., 2023](https://doi.org/10.1021/acs.chemrev.2c00843); [Zhang et al., 2025](https://doi.org/10.1039/D4CP04400B)). Separating electron, hole, and phonon dynamics is necessary to distinguish genuine cooling from a long-lived optical signal caused by filling, screening, or spatial transport ([Hedley et al., 2018](https://doi.org/10.1038/s41598-018-26207-9); [Pasanen et al., 2026](https://doi.org/10.1021/acsenergylett.6c01471)).

## How an answer can be checked

The [materials repository](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/c755c4c61af968fbe9cf6492cb8618d1728cf1c1) contains the runnable checker, tests, and an attributed subset of Fu et al.’s 2017 MAPbI₃ transient-absorption data. The checker requires (i) the exact 3-pump by 7-density sweep and the fixed 50 fs Gaussian reference pulse; (ii) intrinsic, equilibrium-subtracted electron and hole kinetic-energy trajectories from which it recomputes $A_{\mathrm{part}}$ and elapsed $1/e$ crossing times; (iii) forward-observable predictions in `experimental_anchors.csv`; and (iv) predicted ΔA on the finite 0–50 ps Fu reference subgrid.

For Hedley et al., `benchmark_pass` requires at least 15 spectral channels spanning the published emission window, agreement with the three reported rise-time anchors within $\max(50\,\mathrm{fs},20\%)$, the checker’s plotted-spectrum envelope, and the correct ordering of the three anchors. The model must apply the 244 fs-FWHM Gaussian Hedley instrument response before extracting these predicted rise times. For Verkamp et al., the checker scores both carrier curves at $4.2\times10^{19}$, $9.1\times10^{19}$, and $1.4\times10^{20}\,\mathrm{cm}^{-3}$ under the 3.10 eV protocol, with the specified temperature bands and 0.10 ps time-alignment tolerance. In particular, the full $9.1\times10^{19}\,\mathrm{cm}^{-3}$ condition is a fixed measured holdout and must be excluded from parameter fitting. The approximately 100 fs-FWHM response is used for forward-observable comparisons; it is never applied to the intrinsic trajectories used for asymmetry metrics. The LO-lifetime fit values are not accepted as substitutes for carrier cooling times.

The Fu TA checker scores the held-out wavelength rows after one positive affine calibration fitted on training wavelengths. NRMSE is the held-out RMSE divided by the population standard deviation of the corresponding held-out reference values. It separately requires NRMSE $\le0.20$ over 0–50 ps, $\le0.20$ over 0–1 ps, $\le0.25$ for the $E_{\mathrm{probe}}\ge E_g+0.20$ eV tail (equivalently $\lambda\le688.8$ nm at $E_g=1.60$ eV), $\le0.25$ for that tail during 0–1 ps, and $\le0.30$ for adjacent-wavelength spectral gradients in the tail; the held-out/train RMSE ratio must also be $\le1.5$. Negative-delay and later-than-50-ps points are excluded. `benchmark_pass` requires every component to pass. Its wavelength holdout tests within-condition interpolation only; it does not replace the measured 3.10 eV, $9.1\times10^{19}\,\mathrm{cm}^{-3}$ cross-condition holdout. The public experimental acceptance bands are task tolerances, not literature confidence intervals. Dataset licensing and provenance are documented in the [attribution file](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/c755c4c61af968fbe9cf6492cb8618d1728cf1c1/benchmarks/fu2017/ATTRIBUTION.md).

This checker is a numerical benchmark, not proof of a microscopic explanation. It cannot establish that parameters were independently obtained, validate the chosen material dispersion, certify reported confidence regions, or replace review of conservation laws and mechanism ablations. The full physical question remains open even if every finite score passes.

## Sources

1. J. Fu et al., “Carriers, Quasi-particles, and Collective Excitations in Halide Perovskites,” *Chemical Reviews* **123**, 8154–8231 (2023), https://doi.org/10.1021/acs.chemrev.2c00843. Review; identifies disputed slow cooling and unclear high-density electron/hole response to hot phonons.
2. W. Zhang et al., “Advances in hot carrier relaxation dynamics of perovskites with ultrafast time-resolved detection,” *Physical Chemistry Chemical Physics* **27**, 7485–7501 (2025), https://doi.org/10.1039/D4CP04400B. Review of remaining gaps in perovskite hot-carrier relaxation.
3. G. Man, “Towards a single-junction non-concentrator metal halide perovskite hot carrier solar cell: review of current gaps and opportunities in understanding slow hot carrier cooling,” arXiv:2601.16310 (2026), https://arxiv.org/abs/2601.16310. Review preprint; not peer reviewed at retrieval.
4. G. J. Hedley et al., “Hot-Hole Cooling Controls the Initial Ultrafast Relaxation in Methylammonium Lead Iodide Perovskite,” *Scientific Reports* **8**, 8115 (2018), https://doi.org/10.1038/s41598-018-26207-9. Energy-resolved ultrafast PL plus non-adiabatic quantum dynamics; low-fluence baseline and PL-rise-time observable.
5. M. A. Verkamp, J. Leveillee, A. Sharma, M.-F. Lin, A. Schleife, and J. Vura-Weis, “Carrier-Specific Hot Phonon Bottleneck in CH₃NH₃PbI₃ Revealed by Femtosecond XUV Absorption,” *Journal of the American Chemical Society* **143**(48), 20176–20182 (2021), https://doi.org/10.1021/jacs.1c07817. Carrier-resolved XUV+optical transient-absorption experiment and quantitative benchmarks at $4.2\times10^{19}$, $9.1\times10^{19}$, and $1.4\times10^{20}\,\mathrm{cm}^{-3}$.
6. J. Fu et al., “Hot carrier cooling mechanisms in halide perovskites,” *Nature Communications* **8**, article 1300 (2017), https://doi.org/10.1038/s41467-017-01360-3. Fluence-dependent MAPbI₃ transient-absorption study and mechanistic model.
7. J. Fu et al., *Replication Data for: Hot Carrier Cooling Mechanisms in Halide Perovskites*, DR-NTU (Data), https://doi.org/10.21979/N9/VJGWT3. Dataset license: CC BY-NC 4.0. The checker uses one unchanged CSV extracted from “Figure 3.rar”; see the [data attribution](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/c755c4c61af968fbe9cf6492cb8618d1728cf1c1/benchmarks/fu2017/ATTRIBUTION.md).
8. T. Faber, L. Filipovic, and L. J. A. Koster, “The Hot Phonon Bottleneck Effect in Metal Halide Perovskites,” *The Journal of Physical Chemistry Letters* **15**, 12601–12607 (2024), https://doi.org/10.1021/acs.jpclett.4c03133. Numerical method and mechanism baseline.
9. A. Burgos-Caminal et al., “Hot Carrier Mobility Dynamics Unravel Competing Subpicosecond Processes in Lead Halide Perovskites,” *The Journal of Physical Chemistry C* **125**, 98–106 (2021), https://doi.org/10.1021/acs.jpcc.0c08492. THz mobility study; its signal is a transport observable, not a direct carrier-temperature measurement. Associated CC BY 4.0 data: https://doi.org/10.5281/zenodo.4620859.
10. H. P. Pasanen et al., “Busting the Hot-Phonon Bottleneck and Other Myths in Perovskite Photovoltaics,” *ACS Energy Letters* **11**, 5715–5720 (2026), https://doi.org/10.1021/acsenergylett.6c01471. Critical alternative interpretation in a different mixed-halide composition; cited to guard against assuming the bottleneck mechanism.

## Materials

https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/c755c4c61af968fbe9cf6492cb8618d1728cf1c1

## Tools used

OpenAI Codex; Python 3 standard library; GitHub; OpenRSI Physics Commons issue template and contributor instructions. AI assistance is disclosed in `trace/trajectory.md`.

## AI trajectory

See the [redacted preparation log](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/c755c4c61af968fbe9cf6492cb8618d1728cf1c1/trace/trajectory.md). This is a dated and ordered work log; a complete raw Codex session export is not attached.

## Contributors

Xiarui Zhan | Peking University | | xiaruizhan | proposer

## Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

## Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
