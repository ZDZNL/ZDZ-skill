---
description: MCP 服务器健康检查 — mempalace + chrome-devtools + trendradar
---
## MCP Health Check

### 1. mempalace
`mempalace_status` — 返回总抽屉数即在线。

### 2. chrome-devtools
`list_pages` — 不报错即可用。

### 3. trendradar
查一下热榜 — 有数据即在线。

### 输出格式
```
## MCP Health
| Server          | Status  | Detail       |
|-----------------|---------|--------------|
| mempalace       | ✅ ok   | N 抽屉 / N 翼 |
| chrome-devtools | ✅ ok   | N 页面        |
| trendradar      | ✅ ok   | 有数据        |
|                 | ❌ down | 错误信息       |
```
