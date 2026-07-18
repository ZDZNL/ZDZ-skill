---
description: 双段式记忆归档 — session 快照 + MemPalace
---
## 归档协议

执行归档协议（AGENTS.md §7.2b）：

### Stage 1 — Session auto-encode（强制）
- 运行 `python src/session_autoencode.py`
- 输入：完成的里程碑（decision）、验证的事实（fact）、工作流模式（pattern）
- 输出：MemPalace drawer + diary

### Stage 3 — MemPalace KG（按需）
- 如果本次产生了实体关系：`mempalace_kg_add`

### Session 摘要格式
```
## Session Summary
- 完成工作：...
- 关键决策：...
- 涉及文件：...

## Durable Knowledge
- 持久化知识（文件路径、命令、gotchas）

## Open Questions
- 待解决：...
```

### 归档后更新
- [ ] CHRONOS_SESSION_MEMORY.md Action Log 追加
- [ ] WORKFLOW_STATE.md 同步 phase 状态
