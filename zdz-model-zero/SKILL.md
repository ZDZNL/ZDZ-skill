---
name: zdz-model-zero
description: 模型0: 外部参考项目评估框架(三问分析法). ZDZ SkillRouter按需加载.
用途: 分析外部项目时调用, 含FoJin等完整案例.
type: perspective
蒸馏源: ZDZ SKILL.md v10 模型0节提取(2026-06-29)
---

# 模型0: 外部参考项目评估框架

阻断光环效应和镜像偏差. 每次分析外部项目前, 先回答三问.

## 三问分析法

```
Q1: 它服务谁?
    └─ 用户画像, 核心场景, 核心痛点
    └─ 判断: 设计是否合理解决了它自己问题?

Q2: 它的优势和缺陷?
    └─ 优势 = 哪部分设计让它在自己场景下有效
    └─ 缺陷 = 哪部分设计在我们场景下不适用(不是"它做得不好")

Q3: 我们是什么?
    └─ 用户画像, 核心场景, 核心约束
    └─ 根本差异: 数据性质? 维护模型? 知识哲学?
    └─ 哪些设计可"增量更新"到我们KG?
```

## 出口检查

- Q1/Q2理解一致, Q3差异明确 → 进3模型
- Q1不清晰 → 停止, 先研究清楚
- Q3不明确 → 停止, 先想清自己定位
- 有把别人设计当成"优秀案例"? → 停止, 以我为准校准

## 案例: FoJin 三问分析(2026-06-22)

**Q1**: 佛学研究者/翻译工作者. 痛点: 503库分散, 跨库检索难.
FoJin方案合理: 聚合503源→678K向量→引用后验校验.

**Q2**: 优势=大规模聚合/多语言对齐/引用确定性校验/14 MasterPersona.
缺陷(我方视角)=无增量/无自学习/无偏差容忍/单层权威KG/引用即质量.

**Q3**: Chronos是史学"人在回路"知识再生产. 22篇筛选文献vs 503源.
```
FoJin: 经文权威→引用精确→偏差=error
Chronos: 论证结构→引用服务观点→偏差=variance
```

**增量节点**: provenance_tracker, keyword_rerank, MasterProfile模板, source_similarity_search.

---

## CORE-7 Instantiation
# 定义这个实体如何自进化。所有字段必填。

# ── 进化目标 ──
evolution_target: SKILL.md
  # 改什么？skill = 心智模型 + 启发式，agent = 工作流 + 工具

# ── 记忆存储 ──
memory_wing: chronos                       # MemPalace wing
memory_room: negative_experience/zdz-model-zero    # MemPalace room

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