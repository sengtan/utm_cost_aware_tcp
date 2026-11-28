# WORKLOG — Research & Engineering Lab Notebook

> **Format:** Reverse-chronological (newest on top). Keep each entry factual: only record code changes, commands run, and directly observed outputs.

---

## 2026-11-28 | `[Setup]` `SET-00` — Workspace Initialization & Proposal Audit
- **What was done:**
  - Audited Dissertation II proposal draft and CV to align thesis scope with remaining 2-semester timeline and job change.
  - Set up workspace structure (`docs/`, `data/`, `src/`, `experiments/`, `results/`, `tests/`), root tracking files (`AGENTS.md`, `TASKBOARD.md`, `WORKLOG.md`, `DECISIONS.md`), and Git repository linked to `https://github.com/sengtan/utm_cost_aware_tcp.git`.
  - Seeded `TASKBOARD.md` with initial issues from proposal review (`ISS-01` to `ISS-05`, `DAT-01` to `DAT-04`, `ALG-01` to `ALG-03`, `EXP-01` to `EXP-02`, `THS-01` to `THS-03`, `SUP-01`).
- **Key findings / issues identified:**
  - Public TCP datasets (`westermo/test-results-dataset`, ABB `Paint Control` / `IOF/ROL`, `SDC-Scissor`, `TCP-CI`) provide execution durations and historical verdicts, not component-level hardware setup times—confirming the literature gap and motivating a 2-tier validation design (augmented public benchmarks + parameterized synthetic simulator).
  - Section 4.3 analytical proof currently yields lower fault potential for Approach 3 (`0.8`) than Approach 2 (`0.9`), needing revision (`ISS-01`).
  - Windows `python.exe` currently hits the Windows Store execution alias error; need to locate/configure the actual Python environment (`SET-01`).
- **Next small loop:** `SET-01` (configure Python `.venv` + `pytest`) and `ISS-02` / `ISS-01` (lock cost model assumptions & fix analytical proof).
