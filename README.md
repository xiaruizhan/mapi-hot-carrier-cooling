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

公开材料仓库：[xiaruizhan/mapi-hot-carrier-cooling](https://github.com/xiaruizhan/mapi-hot-carrier-cooling)。投稿回执记录的固定材料版本为 `aa17b19d0271fa5a50badfe7ad385b8dca30766b`。

## 问题边界

不把“首次发现电子与空穴冷却不同”作为主张。Hedley et al. 已报告 MAPbI₃ 初期空穴冷却约 100–500 fs、电子冷却约 1–10 ps。题目聚焦这个不对称在注入密度和泵浦超额能量改变时如何演化，以及一个微观非平衡理论能否在独立约束参数下同时解释电子/空穴分辨动力学和实测光谱/输运信号。

按评审意见，标准理论设置已明确为 300 K 室温四方相 MAPbI₃；目标范围是 n₀=10¹⁶–1.4×10²⁰ cm⁻³、泵浦光子能量 2.41–3.10 eV。低注入操作上限为 10¹⁷ cm⁻³，低注入可观测量为能量分辨 PL rise time。初始分配以 A_part=ln(Ē_h/Ē_e) 区分，冷却速率另以 A_cool=ln(τ_e/τ_h) 量化；两者分别按预注册的 20%等效界限和 95%不确定区间判定持续、坍缩、反转或未决。文献若未报告样品相态或晶格温度，将保留该不确定性。

已将 Verkamp et al. (JACS 143, 20176–20182, 2021; DOI 10.1021/jacs.1c07817) 加入最佳已知结果和基准要求：400 nm 激发下，4.2×10¹⁹ cm⁻³ 时 hole 在 400 fs 内降至 1000 K 以下；1.4×10²⁰ cm⁻³ 时 electron 和 hole 均表现 hot-phonon bottleneck。

本地 checker 对 Fu et al. 2017 的 TA 数据只在 0–50 ps 热载流子窗口评分，并独立考核 0–1 ps、约 λ≤688.8 nm 的高能尾以及相邻波长光谱梯度。carrier-energy.csv 必须覆盖 0–50 ps、早期具有非零能量并随时间变化。红队测试确认全零短轨迹、早期窗口置零、高能尾冻结和约 1.13 nm 邻波长平滑都不能通过 `benchmark_pass`。它不单独证明机制归因或完成整个题目的解答；完整解仍需复核 Hedley PL 与 Verkamp carrier-resolved 对照、机制消融、守恒、跨条件预测和专家评议。

## 复现 checker

```sh
python3 -I checker/tests/test_check.py
python3 -I checker/check.py path/to/submission
```

运行结果保存在 [checker/check_output.txt](checker/check_output.txt)。第三方 benchmark 数据的许可是 CC BY-NC 4.0；程序代码是 Apache-2.0；本工作区原创文字按 CC BY 4.0 提交。

## 提交状态

已于 2026-12-16 向 OpenRSI Physics Commons 发布 [Issue #1354](https://github.com/OpenRSI-Foundation/physics-commons/issues/1354)。当前 Issue 为 Open / Backlog、带 `needs-changes` 标签；维护者要求明确相态温度和密度/泵浦范围，增加定量不对称性定义及 Verkamp 基准，并收紧 checker。当前工作区记录的是本地修订稿；公开仓库和 Issue 的评审回复、`/recheck` 仍须在本地验证完成后再更新。投稿不等于被收录，正式题目编号、审核结果和后续 credit 均由 OpenRSI 项目决定。
