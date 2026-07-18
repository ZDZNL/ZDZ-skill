---
name: harness-implement
description: HARNESS 实现阶段 — PROPOSAL 经 Gate 1 accept 后, AI 实现 + 自验证. 含逃逸阀 (小改动可跳过 PROPOSAL). Gate 1 accept 后触发.
---

# harness-implement — 实现 + 逃逸阀

> **Ship** the work. 实现 PROPOSAL, 自验证, 交 Gate 2.

## 逃逸阀 (可跳过 PROPOSAL 的条件)
改动 < 20 行 + 不涉及公共 API + 有现成测试覆盖 → 可跳过 PROPOSAL, 直接实现 + **REPORT Lite** (只填实现对照 + raw sample + 偏差日志). 每模块周期最多 2 次, 超过强制全量.

## 实现步
1. PROPOSAL 经 Gate 1 accept → AI 实现
2. 实现完成后 handoff (diff + PROPOSAL 路径 + SCOPE 路径)
3. fresh context AI 写 REPORT (独立写, 确保偏差报告独立)
4. 调用 harness-code-review skill 执行 Gate 2 两轴审查 -> ZDZ 翻译结果为用户摘要 -> 用户 accept/reject
> Smart zone: 接近 ~120k tokens -> handoff 跨 session, 不 push on degraded.

## 触发
Gate 1 accept → 实现 → handoff → fresh AI 写 REPORT → Gate 2 (harness-code-review)
