---
name: harness-to-spec
description: HARNESS 工件一 — SCOPE.md 起草. AI 理解 ZDZ 需求后起草 SCOPE, ZDZ 确认方向 + 成功标准. ZDZ 说出需求时触发.
---

# harness-to-spec — SCOPE.md 起草

> **Scope** the work. ZDZ 说需求, AI 起草 SCOPE.md, ZDZ 确认后进入 PROPOSAL.

## SCOPE.md 格式

```
## 目标
[一句话]

## 范围
[做什么 / 不做什么]

## 成功标准
[每条可判断, 标注目标可靠度: 90% / 99% / 99.9%]
| # | 标准 | 目标可靠度 |
至少 3 条

## 验收阈值
- smoke 通过率 >= [具体数字]%
- 关键路径 dry-run 必须 [pass/fail 标准]

## 约束
[时间、架构偏好、忌用库、风格]

## 参考资料
[可迁移参考项目路径]

## 逃逸阀声明（可选）
[如果本轮走逃逸阀, AI 写明为什么满足条件]
```

## 触发
ZDZ 说出需求 → AI 起草 SCOPE.md → ZDZ 确认 (reject → AI 重写, accept → 进入 PROPOSAL / harness-implement)
