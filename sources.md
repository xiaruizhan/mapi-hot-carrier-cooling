# 文献、数据与题库状态

**检索日期：2026-12-16（Asia/Shanghai）**

## 综述交叉指出的开放问题

1. J. Fu, S. Ramesh, J. W. M. Lim, and T. C. Sum, “Carriers, Quasi-particles, and Collective Excitations in Halide Perovskites,” *Chemical Reviews* **123**, 8154–8231 (2023), https://doi.org/10.1021/acs.chemrev.2c00843. 综述称慢冷却起源仍有争议，并具体指出高注入下电子与空穴对 hot-phonon effect 的不同响应仍不清楚，TA/TRPL 也难以分离两者的贡献。
2. W. Zhang et al., “Advances in hot carrier relaxation dynamics of perovskites with ultrafast time-resolved detection,” *Physical Chemistry Chemical Physics* **27**, 7485–7501 (2025), https://doi.org/10.1039/D4CP04400B. 综述载流子弛豫进展并概述尚未解决的问题。
3. G. Man, “Towards a single-junction non-concentrator metal halide perovskite hot carrier solar cell: review of current gaps and opportunities in understanding slow hot carrier cooling,” arXiv:2601.16310 (2026), https://arxiv.org/abs/2601.16310. 综述预印本（检索时未同行评议），讨论 hot phonons、Auger heating、band filling、screening/polaron 等机制重叠及理论—实验定量对齐需求。
4. M. Mujahid et al., “Recent Advancements in Understanding Hot Carrier Dynamics in Perovskite Solar Cells,” *Energies* **18**(13), 3543 (2025), https://www.mdpi.com/1996-1073/18/13/3543. 另一篇慢冷却机制综述，用作交叉背景。

## 最佳已知结果与边界

5. G. J. Hedley et al., “Hot-Hole Cooling Controls the Initial Ultrafast Relaxation in Methylammonium Lead Iodide Perovskite,” *Scientific Reports* **8**, 8115 (2018), https://doi.org/10.1038/s41598-018-26207-9. 已有实验与非绝热量子动力学报告低注入初期空穴约 100–500 fs、电子约 1–10 ps 的冷却差异；因此本题不声称首次发现这种差异。
6. J. Fu et al., “Hot carrier cooling mechanisms in halide perovskites,” *Nature Communications* **8**, 2056 (2017), https://doi.org/10.1038/s41467-017-01360-3. 对 MAPbI₃ fluence-dependent transient absorption 作实验和机理分析，提出/量化 hot-phonon bottleneck 与高密度 Auger heating 的作用，估计 LO phonon lifetime 为 (0.6\pm0.1\) ps。
7. T. Faber, L. Filipovic, and L. J. A. Koster, “The Hot Phonon Bottleneck Effect in Metal Halide Perovskites,” *The Journal of Physical Chemistry Letters* **15**, 12601–12607 (2024), https://doi.org/10.1021/acs.jpclett.4c03133. 系综 Monte Carlo 研究载流子—声子和载流子—载流子散射竞争，构成本题的重要方法基线。
8. S. Mocatti et al., “Nonequilibrium Photocarrier and Phonon Dynamics from First Principles: a Unified Treatment of Carrier-Carrier, Carrier-Phonon, and Phonon-Phonon Scattering,” *npj Computational Materials* (2026), https://doi.org/10.1038/s41524-026-02104-y. 已有第一性原理非平衡框架纳入多散射通道（示范材料 MoS₂/h-BN）；本题不声称这类框架不存在。
9. H. P. Pasanen et al., “Busting the Hot-Phonon Bottleneck and Other Myths in Perovskite Photovoltaics,” *ACS Energy Letters* **11**, 5715–5720 (2026), https://doi.org/10.1021/acsenergylett.6c01471. 在不同混合阳离子/卤素铅钙钛矿薄膜中提出 band filling 与扩散可解释特定高 fluence TA 尾；用于界定替代解释，不冒充综述，也不直接外推到 MAPbI₃。
10. A. Burgos-Caminal et al., “Hot Carrier Mobility Dynamics Unravel Competing Subpicosecond Processes in Lead Halide Perovskites,” *The Journal of Physical Chemistry C* **125**, 98–106 (2021), https://doi.org/10.1021/acs.jpcc.0c08492. THz transport/mobility 研究。相应信号是迁移率/电导观测，不是电子温度的直接测量。公开原始数据 DOI 10.5281/zenodo.4620859，元数据标 CC BY 4.0。

## checker 的冻结数据

Fu et al. replication data DOI [10.21979/N9/VJGWT3](https://doi.org/10.21979/N9/VJGWT3) 的记录标注 CC BY-NC 4.0。工作区保留了 `Figure 3.rar` 中的 MAPbI₃ TA 矩阵 CSV，源记录、文件名、协议和许可见 [ATTRIBUTION.md](benchmarks/fu2017/ATTRIBUTION.md)。数据的 log 文件注明 (E_\mathrm{pump}=2.48\,\mathrm{eV})、(n_0=10.4\times10^{18}\,\mathrm{cm}^{-3})；CSV 的 delay 单位为 ps，波长为 nm，TA 轴为 dA。原始矩阵有 512 个波长行、677 个 delay 点，共 235,589 个有限 TA 网格点（2026-12-16 本地解析所得）。

另外两组可供后续扩展 checker 的数据：

- Hedley et al. 2018 原始数据 DOI [10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0](https://doi.org/10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0)，St Andrews 元数据标 CC BY 4.0。
- Burgos-Caminal et al. 2021 数据 DOI [10.5281/zenodo.4620859](https://doi.org/10.5281/zenodo.4620859)，Zenodo 元数据标 CC BY 4.0。

两篇实验的材料批次、脉宽、泵浦和探测协议不能混为一套条件；将它们纳入多模态 checker 时需要分实验建立各自的前向模型。

## Physics Commons 重复检查

此前调研发现相邻问题 PC-511 “Do large polarons account for long carrier lifetimes in lead-halide perovskites?”（`partially_resolved`），但其目标是载流子寿命中的大极化子作用，不是注入密度下的电子—空穴分辨热载流子冷却。PC-5271 是超快非线性光学拓扑判据，目标不同。当前提交前通过 GitHub issue 搜索 `hot carrier`、`carrier cooling`、`perovskite` 再查一次；未发现同一题面。完整目录复核时间与查询记录也见 [trace/trajectory.md](trace/trajectory.md)。

## 许可

原创题面文字：CC BY 4.0；checker 代码：Apache-2.0；`Fu2017_Fig3_MAPbI3_TA.csv`：CC BY-NC 4.0（第三方源许可，独立保留）。
