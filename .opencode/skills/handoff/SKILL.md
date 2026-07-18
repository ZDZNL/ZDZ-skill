---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up. Use when a thread is full or you need to branch off (e.g. into a prototype session) and want a fresh session with current context preserved.
disable-model-invocation: true
---

# Handoff

Write a handoff document summarising the current conversation so a fresh agent can continue the work.

## Process

1. **Save to temp directory** — `C:\Users\ZDZ\AppData\Local\Temp\opencode\handoff\` (pre-approved external dir, not workspace). Filename: `handoff-<YYYYMMDD>-<topic-slug>.md`.

2. **Include sections**:
   - **Context**: what was being worked on, current state, key decisions made
   - **Open questions**: what's unresolved, what the next session should address
   - **Suggested skills**: which skills the next agent should invoke (e.g. `harness-implement`, `diagnosing-bugs`, `grill`)
   - **Artifacts referenced**: paths/URLs to specs, plans, ADRs, commits, diffs — reference, don't duplicate

3. **Do not duplicate** content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL.

4. **Redact sensitive information** — API keys, passwords, personally identifiable information.

5. **If user passed arguments**, treat as description of what next session focuses on, tailor doc accordingly.

## Usage

After writing handoff, open a **new session** and reference the handoff file. Don't continue in place — handoff forks, `/compact` (built-in) continues. Use handoff when you want fresh session + current conversation preserved; use compact when you stay in same conversation and don't mind losing verbatim history.
