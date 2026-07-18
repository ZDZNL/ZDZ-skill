---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like. Throwaway from day one.
---

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

## Pick a branch

Identify which question is being answered — from user's prompt, surrounding code, or by asking:

- **"Does this logic / state model feel right?"** → LOGIC branch. Build a tiny interactive terminal app that pushes the state machine through cases hard to reason about on paper.
- **"What should this look like?"** → UI branch. Generate several radically different UI variations on a single route, switchable via URL search param and floating bottom bar.

Two branches produce very different artifacts — getting this wrong wastes the whole prototype. If ambiguous and user unreachable, default to whichever matches surrounding code (backend module → logic; page/component → UI), state assumption at top.

## Rules (both branches)

1. **Throwaway from day one, clearly marked.** Locate close to where it will be used (next to module/page) so context is obvious — but name so casual reader sees it's a prototype, not production.
2. **One command to run.** Whatever project's existing task runner supports (`pnpm <name>`, `python <path>`, etc). User must start it without thinking.
3. **No persistence by default.** State lives in memory. Persistence is what prototype is *checking*, not something it depends on. If question involves database, hit scratch DB or local file with clear "PROTOTYPE — wipe me" name.
4. **Skip the polish.** No tests, no error handling beyond runnable, no abstractions. Point is to learn fast.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render full relevant state so user sees what changed.
6. **Capture when done.** Fold validated decision into real code, then capture prototype as **primary source**: commit to throwaway branch (out of main), leave context pointer on implementation issue. Capture the answer (verdict + question settled) in issue or commit. Main branch keeps only the validated decision.
