---
description: JENNER 项目健康快照 — PMU 审计
---
## 审计范围
1. 测试状态：pytest 结果（总数 / 通过 / 失败 / 回归）
2. V 版本进度：当前 phase + 已完成 / 未完成里程碑
3. 协议/代码比：AGENTS.md + CONSTRAINTS.md 行数 vs src/ 行数
4. 风险项：21万规模约束逼近情况、CORE-7 合规状态
5. 模块活跃度：最近修改的文件（`git log --oneline -5`）
6. 拦截器：blockers、pending 决策

## 输出格式
- 计分板（绿色/黄色/红色）
- 趋势（上升 / 持平 / 下降）
- 建议下一步（具体可执行）
