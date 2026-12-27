# AGENTS.md — Workspace Context & Operating Rules

## 1. Project Identity
- **Student:** Tan Seng Hooi (UTM Matric: `MEC245056`)
- **Program:** Master of Computer Science (Mixed Mode), Universiti Teknologi Malaysia (UTM)
- **Course:** Dissertation II
- **Supervisor:** Ts. Dr. Johanna Binti Ahmad
- **Title:** *Cost-Aware Test Case Prioritization for Hardware-Dependent Systems: Optimizing Testing Efficiency Through Setup Time Modelling*
- **Timeline:** Final 2 semesters (part-time alongside full-time engineering work; prioritize lean, verifiable, high-impact deliverables).

## 2. Core Research Questions & Objectives
1. **RQ1 / RO1:** How can hardware setup time and configuration complexity be modeled as sequence-dependent cost factors in black-box TCP for hardware-dependent systems?
2. **RQ2 / RO2:** How can multi-objective TCP algorithms (specifically NSGA-II) be adapted to leverage this cost model to minimize total test time while maximizing fault detection?
3. **RQ3 / RO3:** How effective and efficient is the proposed cost-aware TCP compared to random ordering and traditional (cost-unaware / no-sharing) TCP?

## 3. Data & Scope Policy (Important)
- **No proprietary company data:** Do not rely on confidential hearing-aid/employer datasets.
- **Publicly grounded + reproducible (`DEC-13`):** Evaluate on the cited public **Westermo Test Results Dataset** augmented with transparent, deterministic setup-component models (`cfg_signature`, `sys_profile`) and prior-calibrated `0.2x / 1.0x / 5.0x` setup-cost regimes. (Earlier ABB Robotics and synthetic testbed artifacts remain archived in the repo, while Chapter 3 documents why alternative benchmarks were considered and excluded.)
- **Black-box assumption:** No source-code coverage or AST-diff inputs; prioritization uses only test execution durations, historical failure outcomes, and test-environment setup/component requirements.

## 4. Workspace Map
- `AGENTS.md` — Stable project context, math/code conventions, and session rules (this file).
- `TASKBOARD.md` — Living backlog of Big Loops, Small Loops, open issues, and fixes.
- `WORKLOG.md` — Reverse-chronological lab notebook of every session, experiment, and result.
- `DECISIONS.md` — Numbered architectural & methodological decisions (for thesis & viva defense).
- `docs/` — Proposal documents, chapter drafts, figures, UTM formatting guide (`docs/utm_thesis_guidelines_2023.md`), and supervisor notes.
- `thesis/` — Initial dissertation draft, proposal form, and UTM reference template.
- `data/raw/` — Unmodified public benchmark downloads (gitignored if large; keep provenance notes).
- `data/processed/` — Cleaned, normalized test suites ready for experiments.
- `data/synthetic/` — Parameterized synthetic test suites for sensitivity experiments.
- `src/` — Reusable Python modules (`cost_model`, `metrics`, `baselines`, `cost_nsga2`, data loaders).
- `experiments/` — Reproducible scripts/configs to run evaluations and generate figures/tables.
- `results/` — Experiment CSV/JSON outputs, plots, and statistical test summaries.
- `tests/` — `pytest` unit tests verifying cost equations, metrics, constraints, and algorithm invariants.

## 5. Big & Small Loops Workflow
We work in two nested cadences:
- **Big Loops (Milestones):** `[L1-Model]` Cost model & math hardening → `[L2-Data]` Public benchmarks & synthetic generator → `[L3-Algo]` Baselines, Cost-Aware NSGA-II & statistical experiments → `[L4-Thesis]` Thesis updates & defense prep.
- **Small Loops (30–90 min sessions):** Pick **one** concrete item from `TASKBOARD.md` → implement/analyze → verify with `pytest` or a runnable check → log observed results in `WORKLOG.md` → update `TASKBOARD.md`.

### Mandatory Session Protocol for the AI Agent
1. **Start of session:** Read `TASKBOARD.md` and the latest entry of `WORKLOG.md` (plus `DECISIONS.md` if changing methodology) before proposing or editing work.
2. **Evidence & Integrity:** Never fabricate, extrapolate, or smooth experimental results. Only record numbers, timings, and test passes directly observed from tool outputs or files in this repo.
3. **Test the math:** Any change to cost calculations, APFD/APFDc, or sequence constraints must have corresponding `pytest` unit tests in `tests/`.
4. **End of loop:** Update `TASKBOARD.md` (mark done, add newly discovered bugs/issues) and prepend a concise dated entry to `WORKLOG.md`. Record major methodological pivots in `DECISIONS.md`.
5. **Keep `AGENTS.md` lean:** Put mutable tasks in `TASKBOARD.md` and session history in `WORKLOG.md`. Keep this file focused on evergreen rules and canonical conventions.

## 6. Canonical Modelling & Evaluation Conventions
*(Update only via `DECISIONS.md` when formally refined in Loop 1.)*
- **Cost Model (Eq. 4.1–4.3):**
  - First test $T_1$: $\text{Cost}(T_1) = \sum_{c \in A(T_1)} S(c) + R(T_1)$
  - Subsequent test $T_i$ ($i \ge 2$): $\text{Cost}(T_i) = \sum_{c \in (A(T_i) \setminus A(T_{i-1}))} S(c) + R(T_i)$
  - Total makespan: $\text{TotalTime}(L) = \text{Cost}(T_1) + \sum_{i=2}^{k} \text{Cost}(T_i)$
  - *Bench-state assumption (`DEC-03` / `ISS-02`):* Exclusive active-rig isolation (unused components $A(T_{i-1}) \setminus A(T_i)$ are cleared on transition; teardown folded into $S(c)$; $R(T_i) = E(T_i) + \rho(T_i)$ covers execution + mandatory non-shareable per-test reset). See `docs/cost_model_assumptions.md`.
- **Evaluation Metrics & Protocol (`DEC-11`):**
  - **Primary Evaluation Scope:** Westermo `(system, jid)` sessions (`sessiontype='N'`, `rel='M'`, valid `{0, 1}` unique tests taking the final valid run; earlier history for fault potential & `oduration`, recent window for evaluation; setup-to-execution ratios at `0.2x / 1.0x / 5.0x`).
  - **Total Testing Time (Makespan):** Full-suite execution + sequence-dependent setup time.
  - **APFD** & **APFDc:** Standard and cost-cognizant Average Percentage of Faults Detected across the prioritized sequence.
  - **Recall@Budget / Faults@Budget:** Faults detected before hitting time budget $B$ (e.g., 25%, 50%, 75% of unoptimized time).
- **Reproducibility:** Every stochastic run (Random, NSGA-II) must log fixed random seeds, population size, generations, crossover/mutation rates, and runtime.

## 7. Thesis Writing & Formatting Rules
- **UTM Formatting Standard:** Follow [`docs/utm_thesis_guidelines_2023.md`](./docs/utm_thesis_guidelines_2023.md) (converted from `thesis/Thesis-Guideline-18.10.2023-1-1.pdf` and `thesis/UTM-Thesis-Template-v5-2026-Reference.dotx`) for structure, margins, Word styles (`Heading 1`–`4`, `Para 2 lines`, `Para 4 lines`, `Para 2a`, `Para 4a`, `Caption for Table`/`Figure`, borderless equation tables), chapter-based numbering, pagination, bilingual abstract, references, Turnitin/AI disclosure, and ETD rules.
- **Punctuation:** Do not use em-dashes or semicolons in drafted thesis prose. Use periods, commas, or shorter sentences instead.
- **Clarity and Tone:** Write in simple, direct, and easy-to-understand English at a high-school or diploma reading level. Keep proper technical terms whenever they are accurate and appropriate (for example, `black-box TCP`, `sequence-dependent setup cost`, `APFDc`, `NSGA-II`, `Pareto front`).
- **Paragraph Length:** Prefer short, clear paragraphs so each main idea is easy to follow.
