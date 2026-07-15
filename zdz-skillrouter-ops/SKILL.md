---
name: zdz-skillrouter-ops
thinking_style: analytical
description: SkillRouter调度规则+feedback逻辑. ZDZ SkillRouter按需加载.
用途: 需要调度决策时调用.
type: perspective
蒸馏源: ZDZ SKILL.md v10 SkillRouter节提取(2026-06-29)
---

# SkillRouter 调度规则

## 调度流程

任务关键词 → AGENT_TAG_INDEX.md匹配 → 按 domain > function > method 优先级选人
→ dispatch agent/@ / load skill → 收回报告喂入主模型

## Tag匹配规则

| 优先级 | 匹配维度 | 匹配方式 |
|--------|---------|---------|
| 1 | domain | 完全匹配(如 history.fr → pangguanqun) |
| 2 | function | 动作匹配(如 fn.audit → auditor/karpathy) |
| 3 | method | 方法匹配(如 inversion → munger) |

## 硬规则

- Agent只提供报告, 不决策. ZDZ用3模型合成
- 同一domain不dispatch 2个以上agent
- 每轮最多3实体
- 日常编码/调试不调SkillRouter
- AGENT_TAG_INDEX.md 随新agent/skill加入持续更新(`python scripts/skill_discovery.py`)

## Auto-Discovery

tag未命中: 检查AGENT_TAG_INDEX.md→未更新则重扫→重新匹配→仍不中走3模型.

## Feedback-Aware Dispatch

```bash
python scripts/skill_feedback.py dispatch --skill <name> --task "<task>"
python scripts/skill_feedback.py matching   # 定期检查匹配质量
```

调度决策:
- fitness > 70%且3+次(SETTLED) → 直接dispatch
- fitness 50-70%(WATCH) → 确认后dispatch
- fitness < 50%(REPLACE) → 建议替代方案
- 无记录 → 正常dispatch

## 示例

| 关键词 | 匹配 | dispatch |
|--------|------|----------|
| 历史学分方法论 | domain:history.fr | pangguanqun-perspective + feynman-perspective |
| KG质量、实体去重 | domain:kg, fn:audit | identity-graph-operator(agent) + auditor(agent) |
| 过度工程、行数 | domain:engineering, fn:audit | karpathy-guidelines |
| 认知偏误、忽略什么 | method:inversion | munger-skill |
| 概念是否真实 | method:anti-cargo-cult | feynman-skill |
| 因果关系、证据不足 | method:causality | hume-perspective |
| 话语权力、谁在说话 | method:discourse | foucault-perspective |

---

## CORE-7 Instantiation
# 定义这个实体如何自进化。所有字段必填。

# ── 进化目标 ──
evolution_target: SKILL.md
  # 改什么？skill = 心智模型 + 启发式，agent = 工作流 + 工具

# ── 记忆存储 ──
memory_wing: chronos                       # MemPalace wing
memory_room: negative_experience/zdz-skillrouter-ops    # MemPalace room

# ── 触发阈值 ──
trigger_threshold: 2
  # 同类型偏差多少次触发进化

# ── 验证方案 ──
verification: self_critique
  # 进化后如何验证没有改坏
verification_detail: ""
  # 具体验证步骤描述

# ── 退化防护 ──
degeneration_signals:
  - precision_drop
  - score_drop
  - pattern_reversal
  # 哪些信号触发回滚
rollback_strategy: git_revert
  # 回滚方式

# ── 收敛条件 ──
convergence_rule: "marginal_gain < 10% over 3 evolutions"
  # 什么时候停止进化这个实体

# ── 进化边界 ──
scope_boundary: "不修改其他实体的配置"
  # 什么不改（eg. 不修改其他实体的配置）