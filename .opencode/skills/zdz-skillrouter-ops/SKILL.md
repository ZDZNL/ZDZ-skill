---
name: zdz-skillrouter-ops
description: |
  ZDZ SkillRouter 调度规则声明。代码层在 scripts/skillrouter.py。
  ZDZ 用 match()/route() 决定召集谁，不自己拍板。
type: ops
蒸馏时间: 2026-07-18 (v2, 代码化)
---

# ZDZ SkillRouter · 召集规则声明

调度 matcher 与 router 在 `scripts/skillrouter.py`。ZDZ 调用 `route(query)` 获取固定+弹性的召集建议。固定召集（coding/verification）ZDZ 自动执行，弹性的召集（philosophy/history/product）ZDZ 询问用户后决定。
