# Cost-Aware Test Case Prioritization for Hardware-Dependent Systems

UTM Master of Computer Science (Mixed Mode) — Dissertation II workspace for **Tan Seng Hooi** (`MEC245056`).

## Quick Navigation
- [`AGENTS.md`](./AGENTS.md) — Project context, research rules, and canonical modelling conventions
- [`TASKBOARD.md`](./TASKBOARD.md) — Current issues, fixes, and Big/Small loop backlog
- [`WORKLOG.md`](./WORKLOG.md) — Chronological research & engineering log
- [`DECISIONS.md`](./DECISIONS.md) — Methodological and architectural decisions

## Directory Structure
- `docs/` — Proposal documents, thesis drafts, figures, references
- `data/` — `raw/` (downloaded public benchmarks), `processed/` (cleaned suites), `synthetic/` (sensitivity testbeds)
- `src/` — Cost model, metrics (`APFD`, `APFDc`, `Recall@Budget`), baselines, and Cost-Aware NSGA-II
- `experiments/` — Reproducible experiment runners and plotting scripts
- `results/` — Generated result tables, plots, and statistical test outputs
- `tests/` — Pytest unit tests verifying cost model and evaluation metrics

## Public Dataset Sources
- Westermo Test Results Dataset: https://github.com/westermo/test-results-dataset
- ABB Robotics RETECS benchmarks: https://github.com/mregorova/RETECS
- BootQA confirmation copy: https://github.com/AsmarMuqeet/BootQA

## Environment Setup & Testing (Windows PowerShell)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
```
