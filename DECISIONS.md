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

---

## DEC-03: Exclusive Active-Rig Bench State & Folded Teardown (A1) for Eq. (4.2)
- **Date:** 2026-11-29
- **Status:** Accepted (`ISS-02`)
- **Context:** Eq. (4.2) computes transition setup cost over $A(T_i) \setminus A(T_{i-1})$, leaving three modeling details open: (1) whether unused components persist across unrelated tests or are cleared on transition, (2) whether teardown $D(c)$ is modeled separately from setup $S(c)$, and (3) what per-test overheads belong in $R(T_i)$.
- **Decision:** Adopt **Option A1 (Exclusive Active-Rig Isolation with Folded Teardown)**:
  1. **Active bench state:** Only $A(T_{i-1})$ remains active between consecutive tests; unused components $A(T_{i-1}) \setminus A(T_i)$ are deactivated/cleared to ensure clean-state, interference-free isolation, while shared components $A(T_i) \cap A(T_{i-1})$ remain mounted at zero cost. (A persistent bench cache $\bigcup_{j=1}^{i-1} A(T_j)$ is rejected because it makes full-suite makespan order-invariant, contradicting RO2.)
  2. **Teardown handling:** Folded into $S(c)$ as net configuration lifecycle cost rather than adding an explicit separate $D(c)$ term. Across any sequence starting and ending clean, every setup is paired with one teardown, yielding identical total makespan and identical optimal orderings as explicit $D(c)$ under $S'(c) = S(c) + D(c)$, without inventing a second unmeasured parameter for public benchmarks (`Westermo`, `ABB`). (`src/cost_model.py` may optionally support `D(c)=0` by default for auxiliary synthetic checks.)
  3. **Fixed per-test runtime $R(T_i)$:** Defined as $E(T_i) + \rho(T_i)$ (execution duration plus mandatory non-shareable per-test reset/cleanup).
- **Consequences:** Preserves Eq. (4.1)–(4.3) as written, enables strong makespan and `APFDc` gains for Cost-Aware NSGA-II (including immediate reuse/retests), and simplifies parameter grounding in `DAT-03` and `DAT-04`. Worked numerical examples (A1 vs. A2 and retest savings) are documented in [`docs/cost_model_assumptions.md`](./docs/cost_model_assumptions.md).

---

## DEC-04: Evaluation Dataset Selection — Westermo (Primary) + ABB (Secondary) + Synthetic Generator
- **Date:** 2026-11-30
- **Status:** Accepted
- **Context:** With proprietary hearing-aid data inaccessible (`DEC-01`), evaluation requires public benchmarks. The TCP literature offers several candidate datasets, but the thesis's focus on **hardware-dependent systems** with **sequence-dependent setup costs** narrows the field. No public dataset natively includes component-level hardware setup times — this is the literature gap motivating the research — so any chosen dataset requires transparent setup-component augmentation (`DAT-03`). The question is: how many and which real datasets, balanced against part-time timeline constraints?

### Candidates Considered

| Dataset | Domain | Has Durations | Has Verdicts | Hardware/Embedded Context | Component-Mapping Potential | Used In |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Westermo Test Results** | Network equipment (routers, switches) | ✅ `oduration` | ✅ `result` | ✅ Industrial embedded | High — `system`, `path`, `parameters` columns map naturally to hardware configurations | Engström et al. (2024) |
| **ABB Paint Control** | Robotics (paint line controller) | ✅ per-cycle | ✅ per-cycle | ✅ Industrial automation | Moderate — simpler metadata, but test groupings by subsystem are inferrable | Spieker et al. (2017, RETECS); 20+ follow-up TCP papers |
| **ABB IOF/ROL** | Robotics (I/O function / robot offline) | ✅ per-cycle | ✅ per-cycle | ✅ Industrial automation | Moderate — same structure as Paint Control | Spieker et al. (2017, RETECS) |
| TCP-CI (Google, Alibaba, etc.) | Pure software CI/CD | ✅ | ✅ | ❌ No hardware context | Low — web/cloud services, no physical setup concept | Yaraghi et al. (2022) |
| SDC-Scissor | Self-driving car simulation | ✅ | ✅ | ❌ Simulation only | Low — no physical rig or component swapping | Birchler et al. (2022) |
| SIR / Defects4J | Software unit testing | ✅ | ✅ | ❌ White-box / coverage-based | None — violates black-box assumption (RQ1) | Rothermel et al.; Just et al. |

### Decision

Adopt a **3-tier evaluation design**:

1. **Westermo Test Results Dataset (Primary):**
   - Richest metadata among public embedded/industrial TCP datasets. The `system`, `path`, and `parameters` columns provide a defensible, transparent basis for mapping tests to hardware setup components (`DAT-03`), grounding the cost model (Eq. 4.1–4.3) in real industrial test structure.
   - Provides the strongest demonstration that the proposed cost model captures genuine hardware-dependent configuration patterns.

2. **ABB Robotics — Paint Control & IOF/ROL (Secondary / Comparability):**
   - The most widely cited TCP benchmark in the literature (Spieker et al. 2017, RETECS). Using it enables **direct comparison** of proposed NSGA-II results against published baseline numbers from 20+ prior papers.
   - Simpler dataset structure means lower implementation effort (small suite sizes, clean CSV format, existing data loaders available from RETECS replications).
   - Component mapping will be more synthetic than Westermo's (fewer natural metadata fields), but this is acceptable for a secondary benchmark and is transparently documented.

3. **Controlled Synthetic Testbed Generator (`DAT-04`):**
   - No real dataset includes native setup times — this is the core literature gap. The generator fills this by producing test suites with known ground-truth component structures, enabling controlled sensitivity analysis across:
     - Setup-to-execution ratio (low / medium / high overhead regimes)
     - Component-sharing density (sparse → dense overlap)
     - Fault-potential skew
     - Suite sizes ($N \in \{50, 100, 200\}$)
   - Provides the controlled experiments that fixed real datasets cannot: isolating which cost-model parameters drive the largest gains.

### Why Not Fewer (1 Real Dataset)?

- A single real benchmark + synthetic is *acceptable* for a Master's thesis but invites the examiner question: *"Would your method generalize to a different domain?"*
- Two benchmarks from **distinct industrial domains** (networking equipment vs. robotics manufacturing) pre-empt this by demonstrating cross-domain applicability.
- The marginal effort of ABB is low (small, clean, well-documented dataset with existing loaders) relative to the generalizability benefit.

### Why Not More?

- Additional datasets (TCP-CI, SDC-Scissor, SIR) are either **not hardware-dependent** (weakening the thesis framing), **simulation-only** (no physical setup concept), or **white-box/coverage-based** (violating the black-box assumption in RQ1).
- Each additional dataset multiplies implementation effort: data loader, component-mapping design and justification, full experiment runs (algorithms × seeds), and results analysis. At part-time pace in 2 semesters, deeper analysis on 2 + synthetic > shallow analysis on 5.
- If genuinely hardware-native datasets (e.g., automotive HiL/SiL validation logs, embedded ECU test suites) become publicly available, they could be added as supplementary evaluation, but none are currently accessible — this is itself evidence of the literature gap.

### Dataset Selection Criteria (for Chapter 4 write-up)

The following criteria guided benchmark selection:
1. **Industrial / embedded systems origin** — the dataset must come from a hardware-dependent or embedded system testing context, not pure software CI.
2. **Black-box observability** — test execution durations and pass/fail verdicts must be available without requiring source-code coverage or structural analysis.
3. **Sufficient metadata for component mapping** — the dataset must contain fields (test identifiers, subsystem labels, configuration parameters, or environment descriptors) that support transparent, defensible mapping to hardware setup components.
4. **Established use in TCP literature** — preference for datasets already cited in peer-reviewed TCP research, enabling comparison with published results.
5. **Public availability and reproducibility** — the dataset must be freely downloadable for independent replication.

- **Consequences:** Fixes the evaluation scope for `DAT-01` through `DAT-04`. Westermo is the primary evaluation target; ABB provides cross-domain comparability; the synthetic generator enables controlled parameter sensitivity. The 5 selection criteria should be stated in Chapter 4, Section 4.2 to pre-empt viva questions about dataset choice.
