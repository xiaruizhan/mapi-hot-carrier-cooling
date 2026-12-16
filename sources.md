# 文献、数据与题库状态

**检索日期：2026-12-16（Asia/Shanghai）**

## 综述交叉指出的开放问题

1. J. Fu, S. Ramesh, J. W. M. Lim, and T. C. Sum, “Carriers, Quasi-particles, and Collective Excitations in Halide Perovskites,” *Chemical Reviews* **123**, 8154–8231 (2023), https://doi.org/10.1021/acs.chemrev.2c00843. 综述称慢冷却起源仍有争议，并具体指出高注入下电子与空穴对 hot-phonon effect 的不同响应仍不清楚，TA/TRPL 也难以分离两者的贡献。
2. W. Zhang et al., “Advances in hot carrier relaxation dynamics of perovskites with ultrafast time-resolved detection,” *Physical Chemistry Chemical Physics* **27**, 7485–7501 (2025), https://doi.org/10.1039/D4CP04400B. 综述载流子弛豫进展并概述尚未解决的问题。
3. G. Man, “Towards a single-junction non-concentrator metal halide perovskite hot carrier solar cell: review of current gaps and opportunities in understanding slow hot carrier cooling,” arXiv:2601.16310 (2026), https://arxiv.org/abs/2601.16310. 综述预印本（检索时未同行评议），讨论 hot phonons、Auger heating、band filling、screening/polaron 等机制重叠及理论—实验定量对齐需求。
4. M. Mujahid et al., “Recent Advancements in Understanding Hot Carrier Dynamics in Perovskite Solar Cells,” *Energies* **18**(13), 3543 (2025), https://www.mdpi.com/1996-1073/18/13/3543. 另一篇慢冷却机制综述，用作交叉背景。

## 最佳已知结果与边界

5. G. J. Hedley et al., “Hot-Hole Cooling Controls the Initial Ultrafast Relaxation in Methylammonium Lead Iodide Perovskite,” *Scientific Reports* **8**, 8115 (2018), https://doi.org/10.1038/s41598-018-26207-9. 2.41 eV 激发下的能量分辨超快 PL 与非绝热动力学：hole cooling 约 100–500 fs、electron cooling 约 1–10 ps。图中列出的 PL rise-time 示例为 2.06 eV / 120 fs、1.77 eV / 330 fs、1.57 eV / 655 fs。以 1030 nm、100 fs 激光基频倍频到 515 nm；倍频泵脉冲宽度没有单独报告。PL-rise 拟合使用 244 fs-FWHM Gaussian 仪器响应。论文称在所测 fluence 的两倍变化范围内 kinetics 没有功率依赖，但未给出绝对载流子密度，因此不把它等同于本题 $n_{\rm ref}$。Hedley research-data DOI [10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0](https://doi.org/10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0)，记录标 CC BY 4.0；本 checker 不复制其原始数据文件。
6. M. A. Verkamp, J. Leveillee, A. Sharma, M.-F. Lin, A. Schleife, and J. Vura-Weis, “Carrier-Specific Hot Phonon Bottleneck in CH₃NH₃PbI₃ Revealed by Femtosecond XUV Absorption,” *Journal of the American Chemical Society* **143**(48), 20176–20182 (2021), https://doi.org/10.1021/jacs.1c07817. 44–58 eV 飞秒 XUV 与光学 TA 联合实现 carrier-specific 测量；400 nm（3.10 eV）激发下初始 hole 温度约为 electron 温度的 3.5 倍。n₀=4.2×10¹⁹ cm⁻³ 时 hole 温度在 400 fs 内降至约 1000 K 的 XUV 检测限以下，electron 仍受 bottleneck 限制；中间点 n₀=9.1×10¹⁹ cm⁻³ 是 hole bottleneck onset：主文描述 hole 温度约从 5000 K 降到 1 ps 时约1500 K 后转为慢冷却，图注概述平台约2000 K；其 LO 拟合寿命 0.3±0.1 ps 是拟合参数。n₀=1.4×10²⁰ cm⁻³ 时两种载流子均 bottleneck，拟合 LO 寿命分别为 hole 0.5±0.1 ps、electron 0.7±0.1 ps。这些 LO 寿命都不能冒充 carrier cooling time。XUV 样品约70 nm、置于50 nm Si₃N₄ 上，XRD与室温四方相一致且残余 PbI₂ 很少；独立制备的 OTA 样品在玻璃上。总仪器响应约100 fs FWHM。Supporting Information DOI 10.1021/jacs.1c07817.s001 标注 CC BY-NC 4.0。曲线温度容差由本题设定为宽范围任务阈值，不是论文误差条。
7. J. Fu et al., “Hot carrier cooling mechanisms in halide perovskites,” *Nature Communications* **8**, article 1300 (2017), https://doi.org/10.1038/s41467-017-01360-3. 对 MAPbI₃ fluence-dependent transient absorption 作实验和机理分析，提出/量化 hot-phonon bottleneck 与高密度 Auger heating 的作用，估计 LO phonon lifetime 为 0.6±0.1 ps。2018 年 correction 是 article 238，只修正作者单位；并非 article 2056。
8. T. Faber, L. Filipovic, and L. J. A. Koster, “The Hot Phonon Bottleneck Effect in Metal Halide Perovskites,” *The Journal of Physical Chemistry Letters* **15**, 12601–12607 (2024), https://doi.org/10.1021/acs.jpclett.4c03133. 系综 Monte Carlo 研究载流子—声子和载流子—载流子散射竞争，构成本题的重要方法基线。
9. S. Mocatti et al., “Nonequilibrium Photocarrier and Phonon Dynamics from First Principles: a Unified Treatment of Carrier-Carrier, Carrier-Phonon, and Phonon-Phonon Scattering,” *npj Computational Materials* (2026), https://doi.org/10.1038/s41524-026-02104-y. 已有第一性原理非平衡框架纳入多散射通道（示范材料 MoS₂/h-BN）；本题不声称这类框架不存在。
10. H. P. Pasanen et al., “Busting the Hot-Phonon Bottleneck and Other Myths in Perovskite Photovoltaics,” *ACS Energy Letters* **11**, 5715–5720 (2026), https://doi.org/10.1021/acsenergylett.6c01471. 在不同混合阳离子/卤素铅钙钛矿薄膜中提出 band filling 与扩散可解释特定高 fluence TA 尾；用于界定替代解释，不冒充综述，也不直接外推到 MAPbI₃。
11. A. Burgos-Caminal et al., “Hot Carrier Mobility Dynamics Unravel Competing Subpicosecond Processes in Lead Halide Perovskites,” *The Journal of Physical Chemistry C* **125**, 98–106 (2021), https://doi.org/10.1021/acs.jpcc.0c08492. THz transport/mobility 研究。相应信号是迁移率/电导观测，不是电子温度的直接测量。公开原始数据 DOI 10.5281/zenodo.4620859，元数据标 CC BY 4.0。

本题的标准化理论参考设置限定为室温四方相 MAPbI₃、晶格温度 300 K；研究范围为 n₀=10¹⁶–1.4×10²⁰ cm⁻³ 和泵浦光子能量 2.41–3.10 eV。文献数据来自各自薄膜、基底、脉冲和探测响应，不能仅凭“MAPbI₃”标签将相态或温度默认为一致。定量分开初始能量分配和冷却速率的指标、20%等效界限以及 95%不确定度判定见 [issue.md](issue.md)。

## 第二轮评审闭环

2026-12-16 22:08（北京时间）维护者第二轮指出：原 $A_{\rm low}(E_p)$ 使用整个低注入区间而不唯一，泵浦波形/零时刻未定义，本征量和仪器卷积混淆，$A_{\rm part}$ 以总动能比值与“超额能量”解释不一致，$\tau_s$ 未扣除 $t_0$；且 Hedley / Verkamp 无数值评分、9.1×10¹⁹ cm⁻³ onset 未纳入，原 held-out 仅为同一 TA 图波长切分。当前题面、manifest 合同和 checker 已逐项改为固定 $n_{\rm ref}$、50 fs Gaussian、固定 SOC 色散的平衡基线扣除、elapsed crossing、公开曲线容差和整个实测 onset condition holdout。工件的验证结果与评论请求状态另记于本文件的最新版本。

## checker 的冻结数据

Fu et al. replication data DOI [10.21979/N9/VJGWT3](https://doi.org/10.21979/N9/VJGWT3) 的记录标注 CC BY-NC 4.0。工作区保留了 `Figure 3.rar` 中的 MAPbI₃ TA 矩阵 CSV，源记录、文件名、协议和许可见 [ATTRIBUTION.md](benchmarks/fu2017/ATTRIBUTION.md)。数据 log 文件注明 2.48 eV 泵浦和 n₀=10.4×10¹⁸ cm⁻³；CSV delay 单位为 ps，波长为 nm，TA 轴为 ΔA。矩阵有 512 个波长行、677 个 delay 点；delay 范围为 −5.29658 至 5254.22 ps，其中 394/677（58.2%）大于 50 ps，43/677（6.35%）小于 0。checker 仅对 0–50 ps 热载流子窗口计分，并将 0–1 ps、高能尾和邻波长梯度作为独立门槛。共有 235,589 个有限 TA 网格点（2026-12-16 本地解析所得）。

另有两组可供后续扩展 checker 的数据：

- Hedley et al. 2018 原始数据 DOI [10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0](https://doi.org/10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0)，St Andrews 元数据标 CC BY 4.0。
- Burgos-Caminal et al. 2021 数据 DOI [10.5281/zenodo.4620859](https://doi.org/10.5281/zenodo.4620859)，Zenodo 元数据标 CC BY 4.0。

三组实验的材料批次、脉宽、泵浦和探测协议不能混为一套条件；checker 中的 Fu TA 数值测试是其中一个可复现子任务，Hedley PL 和 Verkamp carrier-resolved constraints 必须分别按原始实验的前向响应对比。

## Physics Commons 重复检查

此前调研发现相邻问题 PC-511 “Do large polarons account for long carrier lifetimes in lead-halide perovskites?”（`partially_resolved`），但其目标是载流子寿命中的大极化子作用，不是注入密度下的电子—空穴分辨热载流子冷却。PC-5271 是超快非线性光学拓扑判据，目标不同。提交前通过 GitHub issue 搜索 `hot carrier`、`carrier cooling`、`perovskite` 再查一次；未发现同一题面。完整目录复核时间与查询记录也见 [trace/trajectory.md](trace/trajectory.md)。

## 许可

原创题面文字：CC BY 4.0；checker 代码：Apache-2.0；`Fu2017_Fig3_MAPbI3_TA.csv`：CC BY-NC 4.0（第三方源许可，独立保留）。
