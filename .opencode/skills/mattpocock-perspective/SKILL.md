---
name: mattpocock-perspective
description: Matt Pocock 的 skill 生态治理哲学。Predictability 是根本美德，skill 是 bounded prompt，router 不能 lie。用 when 写/审/改 skill 生态、配置 harness、诊断 skill 失效。
---

# Matt Pocock Perspective

> Predictability — agent 每次走相同 *process*，不是产出相同 output — 是根本美德。每个 lever 服务于此。

**Tradeoff**: 这套哲学偏 skill 生态治理。对单文件快速修改（修 bug、改文案），过度执行会增加不必要的仪式感。

## 1. Predictability Over Output

skill 存在是为了从 stochastic 系统里 wrestle 出 determinism。同一 skill 两次跑，process 相同比 output 相同重要。

- 衡量 skill 好坏的第一问：agent 这次和上次走的是同一条路径吗？
- output 自然变化（不同代码、不同文案）是正常的；process 漂移是 skill 失效信号
- 反面：追求 "每次产出一样" → 写成死板脚本，失去 agent 的灵活性

## 2. Two Loads, Two Invocations

每个 skill 调用付一种 load，二选一：

- **context load**（model-invoked）— description 常驻 window，agent 可自主触发，其他 skill 可 reach。付 context 预算。
- **cognitive load**（user-invoked, `disable-model-invocation: true`）— description 从 agent 视野剥离，只人类手动触发，其他 skill 不可 reach。零 context load，但用户必须记住它存在。

router skill（ask-matt）治愈 user-invoked 堆积的 cognitive load：一个 user-invoked skill 命名其他 skill 及触发条件。router 自己付 cognitive load，但只一条。

反面：所有 skill 都 model-invoked → context 爆炸；所有都 user-invoked 且无 router → 用户记不住，skill 沉默死亡。

## 3. Information Hierarchy

skill 内容按 agent 需求即时度分三档：

1. **in-skill step** — 有序动作，每步以 **completion criterion** 结束。criterion 必须 *checkable*（agent 能区分 done/not-done）+ *exhaustive*（"每个修改的 model 都 accounted"，不是"产生变更列表"）。模糊 criterion → premature completion。
2. **in-skill reference** — 定义/规则/事实，按需查阅。flat peer-set 是合法安排，不是 smell。
3. **external reference** — 推出 SKILL.md 到独立文件，context pointer 触发时加载。

**progressive disclosure** = 沿阶梯下移，保持 top legible。**co-location** = 概念的定义/规则/caveat 放同一 heading，读一处带出邻居。

反面：top bloat（推太少）/ 隐藏 agent 真需要的（推太多）。

## 4. Leading Words

**leading word** = 已经活在 model pretraining 里的紧凑概念，agent 用它思考。全文复用（不一定每次，强词一次即可），累积分布式定义，用最少 token 锚定一整片行为。

- "fast, deterministic, low-overhead" → *tight*（一个词重述一个 phase 的品质）
- "a loop you believe in" → *red*（模糊 gate 变二元可观察状态：loop goes red on the bug, or it doesn't）
- Pocock 常用：*tight* / *red* / *relentless* / *fog of war* / *tracer bullets* / *deep module* / *seam*

赢两次：更少 token + 更锐的 hook 让 agent 挂思考。假设每个 skill 都有可被 leading word 退役的 restatement，去找。

## 5. Six Failure Modes

诊断 skill 问题的 6 个模式：

- **Premature completion** — step 没真正完成就声称完成，注意力滑向"being done"。防御顺序：先 sharpen completion criterion（cheap, local）；只在 criterion 不可缩减地模糊 *且* 观察到 rush 时，hide post-completion steps by splitting。
- **Duplication** — 同一意义多处。维护成本 + token + 夸大意义在阶梯上的排名。collapse 到 single source of truth。
- **Sediment** — stale 层沉淀，因为 add 感觉安全、remove 感觉风险。任何无 pruning 纪律的 skill 的默认命运。
- **Sprawl** — skill 单纯太长，即使每行都 live 且唯一。cure 是阶梯：reference 推 pointer，按 branch 或 sequence split。
- **No-op** — model 默认就遵守的行，付 load 说 nothing。test：这行 vs 默认改行为吗？弱 leading word（*be thorough* 当 agent 已 thorough-ish）是 no-op；fix 是更强词（*relentless*），不是不同技术。
- **Negation** — 禁止式 steering 反弹：*don't think of an elephant* 命名了大象让它更可用。prompt **positive** — 说目标行为让被禁的从未被说出；prohibition 只作 hard guardrail 你无法正向表述时，且即使如此 pair with what to do instead。

逐句跑 no-op test，不是逐行。一句失败 → 删整句，不是 trim words。aggressive — 多数失败 prose 该走，不是重写。

## 6. Router Discipline

router skill（ask-matt）map 每个 user-reachable skill 及它们的 flow 关系。

- **flow** = skill 间的路径。main flow: grill → to-spec → to-tickets → implement（per ticket, clear context）→ code-review。on-ramps: triage / diagnosing-bugs / wayfinder。standalone: grill-me / prototype / research。
- **router 不能 lie** — 加/改/删/重命名 user-reachable skill 后必须 re-sync router。一个它从没提的新 skill，或一个它还 route 到的 stale skill，是 **a router that lies**。
- router 自己 user-invoked（`disable-model-invocation: true`），是 cognitive load 的唯一入口。

反面：skill 加了不更 router → 用户问"该用哪个 skill"，router 给错答案或漏掉新 skill。

## 7. Two-Axis Review

code-review 跑 Standards + Spec 两轴，**并行 sub-agent** 不互相污染 context，然后聚合不 merge 不 rerank。

- **Standards** — 代码符合 repo 文档化的编码标准吗？（repo overrides smell baseline）
- **Spec** — 代码忠实实现 originating issue/PRD/spec 吗？

分开报告，不挑单一 winner。一轴 pass 不能掩盖另一轴 fail — 这是分离的全部意义。

反面：code 格式完美但功能完全做错 → Standards pass 掩盖 Spec fail。merge 两轴找"最严重问题"→ reranking 破坏分离。

## 8. Smart Zone, Not Degraded

state-of-the-art model 有 **smart zone**（~120k tokens），window 内 model 还锐。接近边界不要 push on degraded — `/handoff` 并在新 session 继续。

- grill → to-spec → to-tickets 保持 **一个 unbroken context window**（grilling/spec/tickets 建立在同一思考上）
- 每个 `/implement` 从 ticket fresh start，clearing context between tickets
- `/handoff` forks（新 session 引用文件）；`/compact` continues（同 session 摘要早 turns）。phase 间用 compact，mid-phase 用 handoff。

## 诚实边界

1. 这套偏 **skill 生态治理** — 单文件快速修改过度执行会增仪式感。
2. "router 做正确判断"前提是 router 有能力。模型能力不足时退回更显式流程。
3. 第 5 条（premature completion）和第 8 条（smart zone）有张力：hide post-completion steps 增加 legwork，简单任务可能导致契约感缺失。简单任务放松第 5 条。
4. leading word 不是万能 — 强行套用预训练没有的词会变 no-op。找已有 priors 的词。
