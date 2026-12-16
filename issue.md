## Title

`[New problem] How does injection density reshape electron–hole asymmetry in hot-carrier cooling of MAPbI₃?`

## Field

Condensed matter physics — materials physics, ultrafast dynamics, and halide-perovskite optoelectronics.

## Statement

For a three-dimensional methylammonium lead iodide (MAPbI₃) thin film after above-band-gap photoexcitation, determine how the initially different electron and hole cooling dynamics evolve with photocarrier density and pump excess energy. In particular, does the electron–hole asymmetry persist, collapse, or reverse as hot-phonon reabsorption, carrier–carrier scattering (including Auger heating), screening/polaron formation, and band filling become important?

A complete answer must provide a reproducible nonequilibrium theory that evolves separate electron and hole distributions and the relevant non-equilibrium phonon populations. Its material parameters must be constrained independently of the target cooling traces, with every fitted or imported parameter and its source declared. The calculation must predict, rather than merely fit, (i) the electron and hole mean excess energies versus time and (ii) at least one measured optical or THz observable using the corresponding sample and instrument response. It must compare controlled mechanism ablations and quantify uncertainty. A quantitatively supported negative result is acceptable if it shows that the available observables do not identify the competing mechanisms.

At minimum, the submitted model must reproduce the known low-injection electron–hole asymmetry reported by Hedley et al. and provide a full predicted transient-absorption spectrum for the public MAPbI₃ protocol in Fu et al. (2.48 eV excitation; initial density approximately \(10.4\times10^{18}\,\mathrm{cm}^{-3}\)). A claim about density dependence must include at least one condition not used to determine the model parameters. Data from different papers must be treated with their own stated sample and instrument protocols; they may not be treated as one identical sample.

The question is open at the level of a parameter-independent, carrier-resolved, cross-condition predictive theory. It does not assume that the hot-phonon bottleneck is the dominant mechanism in every sample, nor claim that prior work has not modeled individual mechanisms.

## Best known result

Hedley et al. combined ultrafast photoluminescence and non-adiabatic quantum dynamics for MAPbI₃ and reported initial hot-hole cooling on a 100–500 fs scale and hot-electron cooling on a 1–10 ps scale. Fu et al. measured fluence-dependent MAPbI₃ transient absorption and modeled hot-phonon bottleneck and Auger-heating contributions; their analysis estimates an LO-phonon lifetime of \(0.6\pm0.1\) ps. Faber et al. later used ensemble Monte Carlo to study the competition of carrier–phonon and carrier–carrier scattering in a single-LO-mode Fröhlich model. These results establish important regimes and mechanisms, but do not settle how the carrier-resolved asymmetry changes across injection density and pump excess energy in a theory whose parameters are independently constrained and whose predictions are checked across observables.

The 2023 *Chemical Reviews* survey states that the origin of slow cooling remains disputed and that the high-density hot-phonon response of electrons versus holes is unclear; Zhang et al. (2025) also reviews remaining gaps in hot-carrier relaxation. See the [source notes](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/aa17b19d0271fa5a50badfe7ad385b8dca30766b/sources.md) for exact citations and the scope of these claims.

## Why it matters

Hot-carrier cooling controls how quickly photoexcitation energy is transferred to the lattice and limits proposed hot-carrier photovoltaic schemes ([Fu et al., 2023](https://doi.org/10.1021/acs.chemrev.2c00843); [Zhang et al., 2025](https://doi.org/10.1039/D4CP04400B)). Separating electron, hole, and phonon dynamics is necessary to distinguish genuine cooling from a long-lived optical signal caused by filling, screening, or spatial transport ([Hedley et al., 2018](https://doi.org/10.1038/s41598-018-26207-9); [Pasanen et al., 2026](https://doi.org/10.1021/acsenergylett.6c01471)).

## How an answer can be checked

The [materials repository](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/aa17b19d0271fa5a50badfe7ad385b8dca30766b) contains a runnable Python checker and a frozen, attributed subset of the public Fu et al. 2017 MAPbI₃ transient-absorption data. A submission supplies a machine-readable manifest, separate electron/hole/LO-phonon energy traces, and predicted ΔA over the reference wavelength–delay grid. The checker rejects malformed grids, missing/non-finite predictions, negative excess energies, invalid low-injection reference times, and missing parameter provenance; it applies one global affine calibration determined on training wavelength columns and reports normalized error on held-out wavelength columns. It also includes calibration and adversarial tests. Dataset licensing and provenance are documented in the [attribution file](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/aa17b19d0271fa5a50badfe7ad385b8dca30766b/benchmarks/fu2017/ATTRIBUTION.md).

This numerical checker measures consistency with one published high-density spectrum and known low-injection times. It is not a proof of the microscopic explanation and does not replace expert review of parameter independence, conservation, uncertainty, ablations, or generalization to a held-out fluence/pump condition. A full solution must include those items.

## Sources

1. J. Fu et al., “Carriers, Quasi-particles, and Collective Excitations in Halide Perovskites,” *Chemical Reviews* **123**, 8154–8231 (2023), https://doi.org/10.1021/acs.chemrev.2c00843. Review; identifies disputed slow cooling and unclear high-density electron/hole response to hot phonons.
2. W. Zhang et al., “Advances in hot carrier relaxation dynamics of perovskites with ultrafast time-resolved detection,” *Physical Chemistry Chemical Physics* **27**, 7485–7501 (2025), https://doi.org/10.1039/D4CP04400B. Review of remaining gaps in perovskite hot-carrier relaxation.
3. G. Man, “Towards a single-junction non-concentrator metal halide perovskite hot carrier solar cell: review of current gaps and opportunities in understanding slow hot carrier cooling,” arXiv:2601.16310 (2026), https://arxiv.org/abs/2601.16310. Review preprint; not peer reviewed at retrieval.
4. G. J. Hedley et al., “Hot-Hole Cooling Controls the Initial Ultrafast Relaxation in Methylammonium Lead Iodide Perovskite,” *Scientific Reports* **8**, 8115 (2018), https://doi.org/10.1038/s41598-018-26207-9. Experimental and non-adiabatic dynamics result establishing the low-injection electron/hole asymmetry.
5. J. Fu et al., “Hot carrier cooling mechanisms in halide perovskites,” *Nature Communications* **8**, 2056 (2017), https://doi.org/10.1038/s41467-017-01360-3. Fluence-dependent MAPbI₃ transient-absorption study and mechanistic model.
6. J. Fu et al., *Replication Data for: Hot Carrier Cooling Mechanisms in Halide Perovskites*, DR-NTU (Data), https://doi.org/10.21979/N9/VJGWT3. Dataset license: CC BY-NC 4.0. The checker uses one unchanged CSV extracted from “Figure 3.rar”; see the [data attribution](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/aa17b19d0271fa5a50badfe7ad385b8dca30766b/benchmarks/fu2017/ATTRIBUTION.md).
7. T. Faber, L. Filipovic, and L. J. A. Koster, “The Hot Phonon Bottleneck Effect in Metal Halide Perovskites,” *The Journal of Physical Chemistry Letters* **15**, 12601–12607 (2024), https://doi.org/10.1021/acs.jpclett.4c03133. Numerical method and mechanism baseline.
8. A. Burgos-Caminal et al., “Hot Carrier Mobility Dynamics Unravel Competing Subpicosecond Processes in Lead Halide Perovskites,” *The Journal of Physical Chemistry C* **125**, 98–106 (2021), https://doi.org/10.1021/acs.jpcc.0c08492. THz mobility study; its signal is a transport observable, not a direct carrier-temperature measurement. Associated CC BY 4.0 data: https://doi.org/10.5281/zenodo.4620859.
9. H. P. Pasanen et al., “Busting the Hot-Phonon Bottleneck and Other Myths in Perovskite Photovoltaics,” *ACS Energy Letters* **11**, 5715–5720 (2026), https://doi.org/10.1021/acsenergylett.6c01471. Critical alternative interpretation in a different mixed-halide composition; cited to guard against assuming the bottleneck mechanism.

## Materials

https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/aa17b19d0271fa5a50badfe7ad385b8dca30766b

## Tools used

OpenAI Codex; Python 3 standard library; GitHub; OpenRSI Physics Commons issue template and contributor instructions. AI assistance is disclosed in `trace/trajectory.md`.

## AI trajectory

See the [redacted preparation log](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/aa17b19d0271fa5a50badfe7ad385b8dca30766b/trace/trajectory.md). This is a dated and ordered work log; a complete raw Codex session export is not attached.

## Contributors

Xiarui Zhan | Peking University | | xiaruizhan | proposer

## Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

## Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
