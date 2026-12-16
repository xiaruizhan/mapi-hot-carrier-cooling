# MAPbI₃ 热载流子电子—空穴冷却：OpenRSI 提题工作区

**建议题名：** *How does injection density reshape electron–hole asymmetry in hot-carrier cooling of MAPbI₃?*

**投稿类型：** `[New problem]`（文献已明确指出高密度电子/空穴冷却差异尚不清楚）

**拟署名：** `Xiarui Zhan | Peking University | | xiaruizhan | proposer`

## 工作区内容

- [issue.md](issue.md)：按 OpenRSI 当前 `submit-problem.yml` 结构整理的英文投稿正文。
- [sources.md](sources.md)：综述、已知结果、原始数据与重复题检查记录。
- [checker/](checker/README.md)：可运行的答案包格式、物理合理性与数据基准 checker；含校准及 red-team 测试。
- [benchmarks/fu2017/](benchmarks/fu2017/ATTRIBUTION.md)：Fu et al. 2017 的 MAPbI₃ TA 原始矩阵子集及其独立许可说明。
- [trace/trajectory.md](trace/trajectory.md)：本轮研究与制备轨迹的脱敏记录。
- [投稿回执.md](投稿回执.md)：OpenRSI issue #1354 的链接、署名、初始状态和投稿记录。

公开材料仓库：[xiaruizhan/mapi-hot-carrier-cooling](https://github.com/xiaruizhan/mapi-hot-carrier-cooling)。第二轮修订代码/数据固定在 [commit c755c4c](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/c755c4c61af968fbe9cf6492cb8618d1728cf1c1)；随后发布的投稿文档快照会在回执中另列。当前 issue 仍需维护者复审，不能表述为已收录。

## 问题边界

不把“首次发现电子与空穴冷却不同”作为主张。Hedley et al. 已报告 MAPbI₃ 初期空穴冷却约 100–500 fs、电子冷却约 1–10 ps。题目聚焦这个不对称在注入密度和泵浦超额能量改变时如何演化，以及一个微观非平衡理论能否在独立约束参数下同时解释电子/空穴分辨动力学和实测光谱/输运信号。

本轮按第二次评审意见把定义进一步固定：理论 sweep 是三个泵浦能量乘七个密度；每个泵浦的低注入参照唯一指定为 $n_{ref}=10^{16}\,\mathrm{cm}^{-3}$。标准脉冲为 50 fs 强度 FWHM Gaussian，$t=0$ 是强度峰值，$t_0=0.10$ ps。$A_{part}=\ln(H_h/H_e)$，其中 $H_s$ 从相同固定 SOC 色散的 CBM/VBM 平均动能中扣除同密度、300 K 的 Fermi–Dirac 平衡基线；$A_{cool}$ 的 crossing 时间使用从 $t_0$ 起的 elapsed time。二者只用本征、去卷积轨迹计算，仪器响应只用于 Hedley/Verkamp 的前向可观测量比较。

checker 现要求所有 21 个理论条件、Hedley PL 谱范围和三个文字报告 rise-time 锚点、Verkamp 三密度的 carrier-temperature 锚点，以及确切的 held-out 测量条件 3.10 eV / $9.1\times10^{19}\,\mathrm{cm}^{-3}$。此条件必须从拟合排除，且 9.1×10¹⁹ cm⁻³ 的 hole bottleneck onset 与拟合的 LO lifetime 分开计分。Fu TA 的 wavelength holdout 只作为同一条件内的 spectral interpolation 检查。每个温度/PL 容差均注明为本题的评分约定，而非原文置信区间。

## 复现 checker

```sh
python3 -I checker/tests/test_check.py
python3 -I checker/check.py path/to/submission
```

Checker 同时对 Fu TA 的 0–50 ps、0–1 ps、高能尾和相邻波长梯度评分，并拒绝不完整理论 sweep、虚构 holdout、零/冷却冻结轨迹、零早期 TA、冻结高能尾、邻波长平滑、错误 Hedley 光谱锚点和不满足 Verkamp 9.1×10¹⁹ onset 的预测。运行输出与 red-team 结果记录在 [checker/check_output.txt](checker/check_output.txt)。第三方 benchmark 数据的许可是 CC BY-NC 4.0；程序代码是 Apache-2.0；本工作区原创文字按 CC BY 4.0 提交。

## 提交状态

已于 2026-12-16 向 OpenRSI Physics Commons 发布 [Issue #1354](https://github.com/OpenRSI-Foundation/physics-commons/issues/1354)。维护者第二轮要求固定 low-reference/pulse/time-zero、严谨定义能量与冷却不对称性、量化 Hedley/Verkamp 曲线评分，并把 measured cross-density holdout 固定到 9.1×10¹⁹ cm⁻³。第二轮 checker/red-team 测试 21 项通过；代码/数据快照 [c755c4c](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/tree/c755c4c61af968fbe9cf6492cb8618d1728cf1c1) 已上传到独立分支。Issue 更新和重新审核请求还未发出；目前无收录决定。
