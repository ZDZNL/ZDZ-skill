---
name: grill
description: A relentless interview to sharpen a plan or design. Use when the user wants to stress-test thinking, mentions "grill", or needs to sharpen an idea before building. Branches by codebase presence.
disable-model-invocation: true
---

# Grill

Interview the user relentlessly about a plan, decision, or idea until shared understanding.

## Core discipline (both branches)

- Ask questions **one at a time**, wait for feedback before continuing. Multiple at once is bewildering.
- Walk down each branch of the decision tree, resolving dependencies one-by-one.
- For each question, provide your **recommended answer** — but the decisions are the user's. Put each to them and wait.
- If a *fact* can be found by exploring the environment (filesystem, tools, code), look it up rather than asking. *Decisions* are the user's.
- Do not act until the user confirms shared understanding is reached.

## Branch — has codebase (stateful)

Run grill with domain modeling. Retain what you learn:
- Write glossary terms to `docs/CONTEXT.md` (create if missing) — keep it a clean glossary, not a dump
- Record hard-to-reverse decisions as ADRs in `docs/adr/` (Architecture Decision Records)
- Challenge fuzzy terms, resolve overloaded words ("account" doing three jobs)

## Branch — no codebase (stateless)

Run grill stateless. Save nothing locally, build no `CONTEXT.md`. For sharpening any plan or design that doesn't live in a repo.

## Completion criterion

Shared understanding reached — user confirms the plan/decision is sharp enough to build or hand off. If the user wants to proceed to implementation, route to `harness-to-spec` (multi-session) or `harness-implement` (single-session).
