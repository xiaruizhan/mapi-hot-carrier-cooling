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

本地 checker 对 Fu et al. 2017 的一个高密度 TA 数据集作可复现的数值基准，并检查低密度已知极限及提交文件的基本物理条件。它不单独证明机制归因或完成整个题目的解答；完整解仍需复核机制消融、跨条件预测与专家对方法的评议。

## 复现 checker

```sh
python3 -I checker/tests/test_check.py
python3 -I checker/check.py path/to/submission
```

运行结果保存在 [checker/check_output.txt](checker/check_output.txt)。第三方 benchmark 数据的许可是 CC BY-NC 4.0；程序代码是 Apache-2.0；本工作区原创文字按 CC BY 4.0 提交。

## 提交状态

已于 2026-12-16 向 OpenRSI Physics Commons 发布 [Issue #1354](https://github.com/OpenRSI-Foundation/physics-commons/issues/1354)。Issue 当前为 Open；投稿不等于被收录，正式题目编号、审核结果和后续 credit 均由 OpenRSI 项目决定。
