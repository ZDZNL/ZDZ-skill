---
description: 新 session 启动仪式 — 执行 AGENTS.md §0 First Actions
---

执行 AGENTS.md §0 的 First Actions：

1. 读 CONSTRAINTS.md
2. 读最新 plan（`plans/` 中版本最高）
3. 读 CHRONOS_SESSION_MEMORY.md YAML frontmatter
4. 自动发现 skills：`python scripts/skill_discovery.py`
5. 查 MemPalace：`mempalace_bridge.search` + `kg_query`
6. *(reserved)*
7. 如为新迭代，启动 Canonical Loop
8. 加载 caveman

输出 `Memory: [found / empty]` + 当前状态块。
