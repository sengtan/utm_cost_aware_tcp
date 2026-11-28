# DECISIONS — Methodological & Architecture Decision Log

> Concise record of key thesis pivots and design choices to keep implementation consistent and support viva defense.

---

## DEC-01: Shift from Proprietary Hearing-Aid Data to Public Benchmarks + Setup Simulation
- **Date:** 2026-11-28
- **Status:** Proposed (Pending Supervisor Alignment `SUP-01`)
- **Context:** Original proposal planned to extract test suites and manually measure hardware setup times from a former employer (hearing-aid manufacturing). After changing jobs, proprietary data is inaccessible and non-reproducible.
- **Decision:** Generalize evaluation beyond hearing aids to **hardware-dependent / embedded systems** using:
  1. Cited public industrial/embedded benchmarks (**Westermo Test Results Dataset**, **ABB Robotics Paint Control & IOF/ROL**) augmented with transparent hardware-setup component mappings.
  2. A controlled **synthetic testbed generator** varying setup-to-execution ratio, component sharing density, and time budgets.
- **Consequences:** Improves reproducibility and generalizability for examiners; requires clearly documenting how setup components/costs are attached to public datasets (`DAT-03`) and removing reliance on employer-specific formats.

---

## DEC-02: Workspace Workflow Using Big & Small Loops + Root Tracking Files
- **Date:** 2026-11-28
- **Status:** Accepted
- **Context:** Completing Dissertation II part-time within the final 2 semesters requires short, resumable working sessions with persistent AI context.
- **Decision:** Separate workspace state across four root Markdown files:
  - `AGENTS.md`: Evergreen context, research scope, math/code conventions, and session protocol (auto-loaded by Antigravity).
  - `TASKBOARD.md`: Living backlog organized by Big Loops (`L1`–`L4`) and Small Loops.
  - `WORKLOG.md`: Append-only chronological experiment and engineering log.
  - `DECISIONS.md`: Methodological ADRs for viva traceability.
- **Consequences:** Zero context loss between sessions and clear audit trail for Chapter 4 methodology and thesis defense.
