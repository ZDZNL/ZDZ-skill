---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. Skip phases only when explicitly justified.
---

# Diagnosing Bugs

A discipline for hard bugs. The bug that resists a first glance, the intermittent flake, the regression between two known-good states.

## Phase 1 — Build a tight feedback loop (THIS IS THE SKILL)

Everything else is mechanical. If you have a **tight** pass/fail signal that goes **red** on this bug, you will find the cause. No red-capable command, no Phase 2.

**Be aggressive. Be creative. Refuse to give up.** Try in order: failing test → curl/HTTP script → CLI with fixture → headless browser → replay trace → throwaway harness → property/fuzz loop → bisection harness → differential loop → HITL bash script.

**Tighten**: faster (cache setup, narrow scope) + sharper signal (assert specific symptom, not "didn't crash") + more deterministic (pin time, seed RNG, isolate filesystem).

**Non-deterministic bugs**: goal is higher reproduction rate, not clean repro. Loop 100×, parallelize, add stress. 50% flake is debuggable; 1% is not.

**Cannot build a loop?** Stop explicitly. List what you tried. Ask user for: (a) reproducing environment, (b) captured artifact (HAR/log/core dump), (c) permission for production instrumentation. Do NOT hypothesise without a loop.

**Completion criterion**: name **one command** (already run, paste invocation + output) that is red-capable (catches this specific bug) + deterministic + fast (seconds) + agent-runnable.

If you catch yourself reading code to build a theory before this command exists, **stop**.

## Phase 2 — Reproduce + minimise

Run loop → watch red → confirm it's the user's exact symptom → shrink to smallest scenario that still goes red (cut one at a time, re-run). Done when every remaining element is load-bearing.

## Phase 3 — Hypothesise

Generate **3–5 ranked hypotheses** before testing any. Each falsifiable: "If <X> is cause, then <changing Y> makes bug disappear." Show user before testing (cheap checkpoint, domain knowledge re-ranks).

## Phase 4 — Instrument

One probe per hypothesis. Change one variable at a time. Preference: debugger/REPL > targeted logs > never "log everything and grep". Tag debug logs `[DEBUG-<id>]` for cleanup.

## Phase 5 — Fix + regression test

Write regression test **before fix** — only if correct seam exists (test exercises real bug pattern at call site). No correct seam = the finding (architecture prevents lockdown) → flag for `cc-refactor`. If seam exists: minimised repro → failing test → fix → watch pass → re-run Phase 1 loop.

## Phase 6 — Cleanup + post-mortem

Original repro no longer reproduces + regression test passes + `[DEBUG-...]` removed + throwaway prototypes deleted + correct hypothesis stated in commit. Then ask: what would have prevented this bug? If architectural, hand off to `cc-refactor`.
