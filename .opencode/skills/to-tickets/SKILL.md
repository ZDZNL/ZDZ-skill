---
name: to-tickets
description: Break a plan, spec, or conversation into tracer-bullet tickets, each declaring blocking edges. Use after harness-to-spec when work is multi-session. Local files at .scratch/<feature>/issues/.
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into **tickets** — tracer-bullet vertical slices, each declaring the tickets that **block** it.

## Process

### 1. Gather context
Work from conversation context. If user passes a reference (spec path, plan URL), fetch and read full body.

### 2. Explore codebase (optional)
If not already explored, use `cc-code-reading` to understand current state. Use domain glossary vocabulary, respect ADRs. Look for prefactoring opportunities — "make the change easy, then make the easy change."

### 3. Draft vertical slices
Break work into **tracer bullet** tickets: each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests) — vertical, NOT horizontal. A completed slice is demoable on its own. Each fits a single fresh context window. Prefactoring done first.

Give each ticket **blocking edges** — tickets that must complete before it starts.

**Wide refactor exception**: mechanical change with huge blast radius → sequence as **expand–contract** (add new beside old → migrate in batches → delete old). Don't force into tracer bullet.

### 4. Quiz the user
Present breakdown as numbered list. For each: Title / Blocked by / What it delivers. Ask: granularity right? Blocking edges correct? Merge or split? Iterate until approved.

### 5. Publish tickets (local-markdown tracker)
Write one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first):

```markdown
# <NN> — <Ticket title>

**What to build:** end-to-end behaviour from user's perspective, not layer-by-layer.
**Blocked by:** numbers/titles of gating tickets, or "None — can start immediately".
**Status:** ready-for-agent
- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2
```

Avoid specific file paths or code snippets — they go stale. Exception: prototype snippet encoding a decision (state machine, schema, type shape) — inline, note it came from prototype.

Work the **frontier** (tickets whose blockers are all done) one at a time with `harness-implement`, **clearing context between tickets**.
