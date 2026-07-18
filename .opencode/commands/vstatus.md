---
description: 显示当前 V 版本状态 — 计划/测试/增量/blockers
---
收集以下信息并汇总：

- **当前 phase**：从 WORKFLOW_STATE.md 读 `current_phase`
- **最新 plan**：`plans/` 中版本号最高的 plan，输出标题和里程碑
- **测试状态**：!`pytest tests/ --collect-only 2>$null | Select-String "collected"`!`python -m pytest tests/ --tb=no -q 2>$null`
- **里程碑进度**：plan 中已完成/未完成的 checklist
- **增量统计**：!`git diff --stat`
- **blockers**：从 CHRONOS_SESSION_MEMORY.md 读 blockers
