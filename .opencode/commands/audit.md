---
description: Karpathy 风格审计 — 检查过度工程、scope creep、验证缺失
---
审计当前代码或计划（由 $ARGUMENTS 指定范围）。

范围可选：
- `plan` — 审计 plans/ 最新 plan
- `code` — 审计最近修改的代码（`git diff --stat`）
- `<file>` — 审计指定文件
- 空 — 自动判断：有 plan 改动则审 plan，否则审代码

## 审计标准
1. Think Before Coding — 假设是否显式？不确定处是否标出？
2. Simplicity First — 是否写超过需求的代码？
3. Surgical Changes — 每行改动是否对应需求？
4. Goal-Driven Execution — 验收标准是否可验证？

输出：✅ / ⚠️ / ❌ 三档裁决 + 具体发现
