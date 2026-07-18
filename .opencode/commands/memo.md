---
description: 快速记忆召回 — 从 MemPalace 搜索
---
根据 $ARGUMENTS 搜索相关记忆：

1. 用 mempalace 搜索相关上下文：`mempalace_bridge.search "$ARGUMENTS"` + `mempalace_bridge.kg_query`

搜索后输出：
- Memory: [found / empty]
- 相关决策列表
- 相关事实和模式
