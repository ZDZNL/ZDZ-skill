---
name: harness-code-review
description: HARNESS Gate 2 — 两轴审查 (Spec 轴 + Standards 轴). ZDZ 审 REPORT, 两轴独立判断. REPORT 写完后触发.
---

# harness-code-review — 两轴审查

> **Two-axis review.** Standards 和 Spec 各自 red/green, 一轴 pass 不能掩盖另一轴 fail.

## Gate 2a — Spec 轴 (REPORT 实现对照)
- [ ] 所有成功标准 ✅ 或 ⚠️ (⚠️ 必须有可接受理由)
- [ ] 偏差日志每条有根因 + 影响 + 修正
- [ ] PROPOSAL 的失败模式预测已回查

## Gate 2b — Standards 轴 (REPORT 实现质量)
- [ ] smoke 通过率 >= SCOPE 预定义阈值
- [ ] 原始输出样本 ZDZ 扫过、无直觉警报 (ZDZ 看 raw sample, 不看摘要)
- [ ] 锯齿检查有实质内容 (不是模板话)
- [ ] 反事实自检有实质内容
- [ ] Matt 6 failure modes 逐条查 (premature completion / duplication / sediment / sprawl / no-op / negation)

## REPORT 格式 (fresh context AI 写)
### Spec 轴
- 实现对照 (SCOPE 成功标准逐条)
- 偏差日志 (偏差/根因/影响/修正)
- 失败模式回查

### Standards 轴
- 自验证结果 (smoke 通过率 + dry-run)
- 原始输出样本 (1 典型 + 1 最难 + 1 随机)
- 锯齿检查 (Karpathy)
- 反事实自检 (Karpathy)

### 学习信号
- reject 原因归类 / 新模式 / 建议的 check 规则

## 触发
实现完成 + REPORT 写完 -> ZDZ 审 (Gate 2a + 2b 并行) -> ZDZ 翻译 (将两轴结果翻译为用户摘要: 通过了什么/失败了什么/用户需决定什么) -> 呈给用户 -> accept (交付) / reject (AI 修复)
