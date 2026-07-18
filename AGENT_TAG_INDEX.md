# AGENT TAG INDEX — ZDZ SkillRouter Dispatch Table (v3)

> ZDZ 用 `scripts/skillrouter.py route(query)` 获取固定+弹性的召集建议.
> 四层结构：Subagents / Engineering Primitives / Philosophical Primitives / Product-Side Primitives.
> Tag 优先级：`domain > function > method` (matcher 在 scripts/skillrouter.py).

## 迁移记录

- 2026-07-18 v3: 四层结构重构. ZDZ 从"3模型执行者"改为"召集者". 哲学家从"协处理器"改为"哲学批判 primitive". 历史学家降级为"产品侧 primitive，用户挑选制". zdz-hardware-translate 迁到 karpathy/references/. 17个 nuwa 空人物视角移出 dispatch 表.
- 2026-07-17 OMO Slim 彻底移除：回归 OpenCode 原生 subagent + ZDZ SkillRouter.
- 2026-07-16 去重: systematic-debugging→cc-debug, test-driven-development→cc-tdd, verification-*→qa-verifier+[4.5]门
- 2026-07-17 @designer 从 agent 表移除（UI/UX 由 ZDZ 3 模型决策流处理，不委派给 agent）

---

## Layer 1: Subagents（@ 调用，OpenCode 原生）

| Entity | @tag | type | domain | function | method |
|--------|------|------|--------|----------|--------|
| qa-verifier | `@qa-verifier` | agent | engineering | fn.verify, fn.test | tdd, regression |
| cnki-researcher | `@cnki-researcher` | agent | research | fn.cnki-search, fn.cnki-download | chrome-devtools, captcha-aware |

---

## Layer 2: Engineering Primitives（ZDZ 固定召集，工程决策时双轨审查）

| Entity | type | domain | function | method |
|--------|------|--------|----------|--------|
| mattpocock-perspective | skill | architecture, workflow | fn.guideline, fn.review | orchestrator-routes, context-hygiene, bounded-skill, two-axis-review, sycophancy-guard |
| karpathy-guidelines | skill | coding, engineering | fn.guideline, fn.discipline | simplicity, surgical, goal-driven, think-before-coding, sycophancy-guard |
| andrej-karpathy-perspective | skill | engineering, ai | fn.consult, fn.audit | engineering-realism, jagged-intelligence, iron-man-suit |
| feynman-perspective | skill | verification, education | fn.verify, fn.consult | anti-cargo-cult, naming-vs-understanding |
| ilya-sutskever-perspective | skill | deep-learning, knowledge | fn.consult | compression=understanding, convergence |
| munger-perspective | skill | decision-making, blind-spot | fn.audit, fn.review | inversion, multi-disciplinary, lollapalooza |
| zdz-model-zero | skill | framework | fn.review, fn.consult | three-questions, reference-eval |
| zdz-skillrouter-ops | skill | architecture | fn.dispatch, fn.ops | tag-matching, feedback-dispatch |
| zdz-perspective | skill | framework, architecture | fn.decide, fn.synthesize | convener, digital-twin, bidirectional-translate |
| ask-matt | skill | coding, routing | fn.route, fn.recommend | 5-path-router, flow-mapping |
| grill | skill | planning, design | fn.interview, fn.sharpen | relentless-interview, domain-modeling |
| wayfinder | skill | planning, large-effort | fn.map, fn.decide | decision-tickets, fog-of-war |
| diagnosing-bugs | skill | debugging, engineering | fn.diagnose, fn.fix | tight-feedback-loop, regression-test |
| handoff | skill | cross-session | fn.compress, fn.transfer | context-bridge, fork-session |
| to-tickets | skill | planning, multi-session | fn.split, fn.sequence | tracer-bullet, blocking-edges |
| prototype | skill | design, throwaway | fn.explore, fn.validate | throwaway, logic-ui-branch |
| harness-to-spec | skill | harness, scope | fn.draft, fn.confirm | scope-md, gate-1 |
| harness-implement | skill | harness, implement | fn.build, fn.verify | escape-valve, tdd |
| harness-code-review | skill | harness, review | fn.review, fn.audit | two-axis, standards-spec |
| karpathy-hardware-translate | reference | engineering | fn.reference | hardware-translate, lookup | Path: `.opencode/skills/andrej-karpathy-perspective/references/hardware-translate.md` |

---

## Layer 3: Philosophical Primitives（ZDZ 弹性召集，询问用户后决定）

| Entity | type | domain | function | method |
|--------|------|--------|----------|--------|
| hume-perspective | skill | philosophy.epistemology | fn.consult, fn.critique | causality, empiricism, sycophancy-guard |
| quine-perspective | skill | philosophy.analytic | fn.consult, fn.critique | dependency, ontology, sycophancy-guard |
| gadamer-perspective | skill | philosophy.hermeneutics | fn.consult, fn.critique | horizon-fusion, prejudice, sycophancy-guard |
| feyerabend-perspective | skill | philosophy.science | fn.consult, fn.critique | pluralism, anti-method, sycophancy-guard |
| foucault-perspective | skill | philosophy.power | fn.consult, fn.critique | discourse, archive-silence, sycophancy-guard |
| latour-perspective | skill | philosophy.sociology | fn.consult, fn.critique | actor-network, non-human, sycophancy-guard |
| kuhn-perspective | skill | philosophy.science | fn.consult, fn.critique | paradigm, incommensurability, sycophancy-guard |
| wittgenstein-perspective | skill | philosophy.language | fn.consult, fn.critique | language-game, family-resemblance, sycophancy-guard |

哲学家职责：防走偏 + 现实合理性 + 逻辑漏洞审查.
触发信号：因果/话语/范式/前见/方法论/语言游戏/家族相似/档案沉默/本体论/诠释/多元/权力.

---

## Layer 4: Product-Side Primitives（用户挑选制，常态不进 ZDZ routing）

| Entity | type | domain | function | method |
|--------|------|--------|----------|--------|
| pangguanqun-perspective | skill | history.fr, historiography | fn.simulate | historiography, concept-archaeology, balance |
| xing-laishun-perspective | skill | history.de, modernization | fn.simulate | periodization, economic-primacy, institution-policy |
| zhan_na-perspective | skill | history.fr, modern-society | fn.simulate | regional-lens, power-game, institution |

召集流程：ZDZ 列姓名+领域+方向清单 → 用户挑 → 召集选中的.
常态不进 routing，只在用户显式要求历史学家模拟时触发.

---

## Layer 5: Tool Skills（utility，按需加载，不参与 ZDZ routing 决策）

| Entity | type | domain | function | method |
|--------|------|--------|----------|--------|
| cc-code-reading | skill | read, review | fn.read | - |
| cc-debug | skill | verify, debug | fn.verify | root-cause |
| cc-refactor | skill | verify, refactor | fn.verify | - |
| cc-tdd | skill | test | fn.test | tdd |
| document-review | skill | document, chinese | fn.review, fn.format | gb-15834, punctuation |
| md2docx | skill | document, export | fn.convert, fn.export | python-docx |
| cnki-search | skill | literature.cnki | fn.search | - |
| cnki-download | skill | literature.cnki | fn.download | - |
| cnki-export | skill | literature.cnki | fn.export | - |
| cnki-journal-search | skill | literature.cnki | fn.search | - |
| cnki-journal-index | skill | literature.cnki | fn.lookup | - |
| cnki-journal-toc | skill | literature.cnki | fn.toc | - |
| cnki-navigate-pages | skill | literature.cnki | fn.navigate | - |
| cnki-paper-detail | skill | literature.cnki | fn.detail | - |
| cnki-parse-results | skill | literature.cnki | fn.parse | - |
| codemap | skill | analyze | fn.map | codebase-doc |
| graphify | skill | analyze, visualize | fn.analyze | knowledge-graph |
| nature-academic-search | skill | academic, search | fn.search | - |
| nature-citation | skill | academic, cite | fn.cite | - |
| nature-data | skill | academic, data | fn.write | nature-standard |
| nature-figure | skill | academic, visualize | fn.write | nature-standard |
| nature-paper2ppt | skill | academic, export | fn.export | nature-standard |
| nature-polishing | skill | academic, polish | fn.write | nature-standard |
| nature-reader | skill | academic, translate | fn.read | nature-standard |
| nature-response | skill | academic, review | fn.write | nature-standard |
| nature-reviewer | skill | academic, audit | fn.audit | nature-standard |
| nature-writing | skill | academic, plan | fn.write | nature-standard |
| pdf | skill | read, convert | fn.read | - |
| playwright | skill | automate, debug | fn.automate | browser |

---

## Nuwa 人物视角 Skills（不参与 ZDZ routing，手动加载）

以下 17 个人物视角 skill 由 nuwa-skill-main 生成，不参与 ZDZ 自动 routing. 用户需手动 `skill <name>` 加载.

elon-musk-perspective / mrbeast-perspective / naval-perspective / paul-graham-perspective / steve-jobs-perspective / sun-yuchen-perspective / taleb-perspective / trump-perspective / x-mastery-mentor / zhang-yiming-perspective / zhangxuefeng-perspective / huashu-nuwa / nuwa-skill-main / openai-docs / skill-creator / skill-installer

---

## Dispatch Rules（ZDZ 召集规则）

### 固定召集（ZDZ 自动，不询问用户）

| 意图信号 | 召集 |
|---------|------|
| 工程决策（架构/方案/重构/代码/性能） | Matt Pocock + Karpathy 双轨审查 |
| 验证（测试/审计/回归/gate） | qa-verifier 两实例（Spec 轴 + Standards 轴并行） |
| 外部项目参考评估 | zdz-model-zero 三问 + Matt + Karpathy |

### 弹性召集（ZDZ 询问用户后决定）

| 意图信号 | ZDZ 问用户 | 候选 |
|---------|-----------|------|
| 方案需要哲学审视 | "要不要召集哲学家？" | 8 哲学家（按信号匹配） |
| 历史学家模拟 | 列姓名+领域+方向清单给用户挑 | pang/xing/zhan_na + 未来所有 |
| 产品方向判断 | "要不要召集产品经理？" | 待定 |

### 硬规则

- ZDZ 不执行分析，只召集.
- 固定召集走硬规则，弹性的召集走用户决定.
- 同一 domain 不 dispatch 两个以上 agent（避免冗余）.
- 每轮最多 dispatch 3 个实体（超过 = 上下文膨胀）.
- 历史学家常态不进 routing，必须用户挑选.
- 17 个 nuwa 人物视角不参与 routing，手动加载.

### 路由分工

| 路由层 | 负责者 | 管什么 |
|--------|--------|--------|
| Agent 执行路由 | ZDZ（OpenCode 原生 subagent） | 选哪个 agent 干活 |
| 视角/领域路由 | ZDZ SkillRouter (`scripts/skillrouter.py`) | 选哪个 primitive（工程/哲学/产品侧） |

### 调度基础设施

- matcher + router 代码: `scripts/skillrouter.py`
- dispatch feedback: `scripts/skill_feedback.py`
- skill auto-discovery: `scripts/skill_discovery.py`
- routing golden test: `tests/test_routing.py`

### Auto-Discovery

tag 未命中: 检查 AGENT_TAG_INDEX.md → 未更新则 `python scripts/skill_discovery.py` 重扫 → 重新匹配 → 仍不中走 ZDZ 询问用户.

### Feedback-Aware Dispatch

```bash
python scripts/skill_feedback.py dispatch --skill <name> --task "<task>"
python scripts/skill_feedback.py matching
```

调度决策:
- fitness > 70% 且 3+ 次（SETTLED）→ 直接 dispatch
- fitness 50-70%（WATCH）→ 确认后 dispatch
- fitness < 50%（REPLACE）→ 建议替代方案
- 无记录 → 正常 dispatch
