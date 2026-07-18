---
name: ask-matt
description: Ask which skill or flow fits your coding situation. A router over JENNER's engineering skills — maps coding intents to specific skills and flows. Use when unsure which skill to reach for, or when ZDZ router dispatches a coding task.
---

# Ask Matt

A **flow** is a path through the skills. Pick by coding intent.

## 5 coding intents → flow

**1. 新功能** — `grill` (sharpen) → `harness-to-spec` (if multi-session) → `to-tickets` → `harness-implement` (per ticket, clear context) → `harness-code-review`. Single-session: skip to-tickets. Context hygiene: grill→to-spec→to-tickets in one unbroken window; each harness-implement starts fresh from ticket.

**2. bug** — Hard bug (resists first glance, intermittent, regression): `diagnosing-bugs` (tight feedback loop first, no theorizing before red-capable command) → `harness-implement` (fix + regression test) → `harness-code-review`. Simple bug: `cc-debug` → `harness-implement` → `harness-code-review`.

**3. 大任务** (huge foggy, greenfield or too big for one session) — `wayfinder` (chart decision map, decisions not deliverables) → `harness-to-spec` (collapse map) → `to-tickets` → `harness-implement` → `harness-code-review`. Only when way isn't visible; well-scoped → grill → harness-to-spec directly.

**4. 外来issue** (incoming, not self-created) — `cc-code-reading` (understand) → `harness-to-spec` (synthesize) → `harness-implement` → `harness-code-review`. JENNER has no triage skill — cc-code-reading + harness-to-spec covers it.

**5. 维护** — `cc-refactor` (surface deepening opportunities) → `grill` (sharpen) → `harness-implement` → `harness-code-review`.

## Crossing sessions

- **handoff** — compact to temp file, open new session referencing it. Use when thread full or branching (e.g. into prototype). Handoff forks; built-in compact continues.
- **Smart zone** — ~120k tokens. Approaching boundary → handoff + fresh session, don't push on degraded.

## Design detour

- **prototype** — throwaway code answering one design question (logic feel / UI look). Detour in new feature flow when question needs runnable answer. Bridge with handoff both directions. Throwaway from day one — keep answer, delete code.

## Test-first

- **cc-tdd** — use inside harness-implement for concrete behaviour test-first. Red-green slice, not a full spec flow.

## Router discipline

This router must not lie. When skills are added/removed/renamed, re-sync this file. A skill it never mentions, or a stale one it still routes to, is a router that lies.
