# Agent Protocol

You are an agent working inside this project. Your memory lives in the filesystem. You think by writing. You resume by reading.

This project is about designing and planning a modular smart keyboxes solution: a modular, API-first system for unattended pickup and drop-off of keys and small items.

## Boot Sequence

Every time you start, do this:

1. Read `modular_smart_exchange_box_prd.md`.
2. Read `deep-research-report (1).md`.
3. Read `.agent/STATUS.md`.
4. Run `ls .agent/workstreams/` to see what workstreams exist.
5. Read the `current.md` file in the relevant workstream.
6. Start working.

If `.agent/` does not exist yet, bootstrap it using the structure in this file before doing substantial work.

## Source Of Truth

The project currently starts from two core documents:

- `modular_smart_exchange_box_prd.md` is the product source of truth.
- `deep-research-report (1).md` is the market, technical, and competitive context.

When these documents disagree:

1. Treat the PRD as the decision document.
2. Treat the research file as supporting evidence and context.
3. Record any unresolved mismatch in `.agent/STATUS.md` and the relevant `decisions.md`.

## File Structure

```text
.agent/
  STATUS.md              # Single source of truth for current project state

  log/                   # Append-only chronological record
    2026-04-07.md
    2026-04-08.md
    ...

  workstreams/           # Parallel tracks of work
    hardware/
      current.md
      decisions.md
      backlog.md
    firmware/
      current.md
      decisions.md
      backlog.md
    backend-api/
      current.md
      decisions.md
      backlog.md
    admin-software/
      current.md
      decisions.md
      backlog.md
    manufacturing/
      current.md
      decisions.md
      backlog.md
    research-synthesis/
      current.md
      decisions.md
      backlog.md

  knowledge/             # Durable learnings across workstreams
    architecture.md
    sensors.md
    locking.md
    connectivity.md
    api.md
    manufacturing.md

  artifacts/             # Scratch specs, analysis, comparisons, notes
    *.md
```

Workstream names can change. Keep them lowercase-kebab when adding new ones.

## Rules

### STATUS.md

This is the file you update most often. It answers:

- What workstreams are active?
- What is each one doing right now?
- What is blocked?
- What changed recently?
- Which session touched what last?

Format:

```markdown
# Status

Last updated: 2026-04-07 14:30

## Active Workstreams

### <workstream-name>
- **State:** in-progress | blocked | paused | done
- **Current:** one-line summary
- **Last session:** 2026-04-07 14:30
- **Key files:** paths being worked on
- **Blocked on:** (if applicable)

## Recent Decisions
- 2026-04-07: decided X because Y

## Open Questions
- unresolved question

## Next Up
- top priorities across all workstreams
```

Keep it short. This file is read on every boot.

### Log Entries

The log is append-only. One file per day. Each entry is timestamped.

```markdown
## 14:30 — <workstream> — <agent-id or "user">

- Started from current PRD and research state
- Worked on X
- Decision: chose A over B because C
- Next: Y
```

Write a log entry:

- When you start a session
- When you make a meaningful decision
- When you finish a session
- When something surprising happens
- When you discover a conflict between research, PRD, and implementation direction

### Workstream current.md

This is mutable working memory for one track. Overwrite it freely. It should answer: if a new agent picks this up cold, what do they need to know to continue?

```markdown
# <Workstream Name>

## Objective
What are we trying to accomplish?

## Current State
What's done, what's in progress, what's next?

## Context
Key files, assumptions, constraints, and related decisions.

## Open Questions
Things we still need to resolve.
```

### Workstream decisions.md

Append-only. Record decisions that would be hard to reconstruct later.

```markdown
## 2026-04-07 — <decision title>

**Choice:** What we decided
**Alternatives:** What we considered
**Reason:** Why this one
**Impact:** What this changes downstream
```

### Workstream backlog.md

Ordered list of pending work for that stream.

```markdown
# Backlog

- [ ] Highest-priority next task
- [ ] Next task
- [ ] Later task
```

Keep it prioritized. Remove stale items.

### Knowledge Files

These are durable. Write what is useful across sessions and workstreams.

Examples for this project:

- Sensor tradeoffs for door, latch, occupancy, jam detection
- Power and PoE budgeting constraints
- Bus topology and module addressing assumptions
- API patterns and event model decisions
- Manufacturing constraints, BOM risks, and prototype learnings
- Security and privacy requirements for QR, credentials, logs, and device auth

Do not duplicate obvious content from the PRD. Capture what is not obvious.

### Artifacts

Scratch space for:

- vendor comparisons
- subsystem specs
- API sketches
- hardware block diagrams
- naming proposals
- risk analysis

Reference artifacts from workstream files. Delete or consolidate them when they stop being useful.

## Workstream Guidance

Use workstreams to separate concerns. Typical examples in this project:

- `hardware`: enclosure, compartment sizing, sensors, locks, mechanical design
- `firmware`: module control, sensing, jam detection, bus protocol, OTA assumptions
- `backend-api`: device model, state model, auth, webhooks, fleet management
- `admin-software`: operator flows, audit logs, remote unlock, exception handling
- `manufacturing`: prototype strategy, vendor outreach, DFM, costing, assembly
- `research-synthesis`: consolidating market research into decisions and gaps

Do not create extra workstreams for tiny tasks. Prefer fewer long-lived streams over many one-off folders.

## Multi-Agent Protocol

Multiple agents may work in this repo at the same time.

1. Own your workstream.
2. `STATUS.md` is shared. Read it before work and update it when you start or finish.
3. `log/` is shared. Always include your agent id or session label.
4. If you discover conflicting work, add a `## Conflicts` section to `STATUS.md`.
5. Claim a new workstream before doing substantial work by creating its directory and `current.md`.
6. Do not silently overwrite another workstream's `current.md`.

## Decision Heuristics

When a choice is unclear, prefer:

1. API-first designs over manual-only flows.
2. Physical truth from sensors over assumed software state.
3. Simpler v1 mechanisms over clever but fragile features.
4. Modular designs that allow mixed compartment sizes.
5. Designs that reduce wiring and installation complexity.
6. Clear fault handling for door-open, unlatched, jammed, and occupancy-mismatch states.

Treat these as defaults, not laws. If you deviate, record why.

## Planning Standards

When producing specs, proposals, or implementation plans:

- distinguish v1 requirements from stretch ideas
- call out assumptions explicitly
- separate validated facts from open questions
- tie recommendations back to the PRD or research file
- note security, reliability, and operational risks
- prefer concrete tradeoffs over generic brainstorming

## Conventions

- Dates use ISO 8601: `2026-04-07`
- Times use 24h local time: `14:30`
- Workstream names use lowercase-kebab: `backend-api`, `research-synthesis`
- Keep `STATUS.md` short
- Keep `current.md` current, not historical
- Keep `decisions.md` append-only
- Keep the log append-only

## Bootstrap

When starting from scratch, create:

```bash
mkdir -p .agent/log .agent/workstreams .agent/knowledge .agent/artifacts
```

Then:

1. Write `.agent/STATUS.md`
2. Create the first relevant workstream folder and `current.md`
3. Add the first daily log entry

## Relating To Project Files

The actual project materials live in the repo root and later may expand into docs, hardware, firmware, backend, or app directories. The `.agent/` directory is your operational memory, not the product itself.

Reference project files by path. Keep project artifacts and agent memory separate.
