---
name: wayfinder
description: Plan a huge chunk of work — too big for one session, wrapped in fog — as a shared map of decision tickets. Resolves decisions, not deliverables, until the way is clear. Use for greenfield or huge feature builds.
disable-model-invocation: true
---

# Wayfinder

A loose idea too big for one session, wrapped in fog: the way to the **destination** isn't visible. Wayfinding finds the way, doesn't charge at the destination.

## Plan, don't do

Each ticket resolves a **decision**, not a build slice. Map is done when the way is clear — nothing left to decide. Pull to just do the work → edge of map → hand off to `harness-to-spec`.

## The Map (local-markdown tracker)

JENNER default: local files. Map at `.scratch/<feature-slug>/MAP.md`:

```markdown
## Destination
<what reaching the end looks like — spec, decision, or change. One-two lines.>
## Notes
<domain; skills every session should consult; standing preferences>
## Decisions so far
- [<closed ticket title>](link) — <one-line gist of the answer>
## Not yet specified
<in-scope fog you can't ticket yet; graduates as frontier advances>
## Out of scope
<work ruled beyond the destination; closed, never graduates>
```

## Tickets

Each ticket = one file at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, sized to one ~100K token session. Body: `## Question` + the decision/investigation. Types: **research** (AFK, read docs/APIs) / **prototype** (HITL, raise fidelity) / **grilling** (HITL, default, use `grill`) / **task** (manual work unblocking a decision).

## Fog of war

Map is deliberately incomplete. Beyond live tickets lies fog — decisions you can tell are coming but can't pin down. **Fog or ticket?** Can you state the question precisely now? Ticket if yes (even if blocked); fog if not. Don't pre-slice fog into ticket-sized pieces.

## Invocation

**Chart the map**: name destination (grill) → map frontier breadth-first → create map + tickets → stop. Charting is one session, resolves nothing.

**Work through the map**: load map → claim frontier ticket → resolve (grill/prototype/research) → record resolution + close + update Decisions-so-far → graduate fog. **Never resolve more than one ticket per session** (except research).
