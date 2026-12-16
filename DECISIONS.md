# DECISIONS — Methodological & Architecture Decision Log

> Concise record of key thesis pivots and design choices to keep implementation consistent and support viva defense.

---

## DEC-01: Shift from Proprietary Hearing-Aid Data to Public Benchmarks + Setup Simulation
- **Date:** 2026-11-28
- **Status:** Accepted (Supervisor alignment `SUP-01` confirmed 2026-12-09)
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

---

## DEC-05: Transparent Setup-Component Augmentation for Public Datasets

- **Date:** 2026-11-30
- **Status:** Accepted
- **Context:** Westermo and ABB provide execution durations and historical verdicts, but no native setup-component or setup-time fields. Treating their absence as zero setup cost would preserve a cost-unaware model and would not test RQ1. Assigning undocumented component structure would be difficult to audit.
- **Decision:** Augment public benchmarks through two deterministic mappings:
  1. **Westermo (metadata-derived):** map each test to the union of anonymized `path` word components, `rig:<system>`, and `parameter:<parameters>`. $R(T_i)$ is the observed median test execution duration for test-level analysis.
  2. **ABB (proxy-derived):** map each numeric `Name` to one of 16 deterministic proxy clusters using `Name mod 16`. This is explicitly synthetic metadata, not an inferred robot subsystem.
- **Setup sensitivity:** assign component setup time as $S(c)=q\times$ the benchmark's median test runtime, with $q=0.25$, $1.0$, and $2.0$ for low, medium, and high regimes. These regimes use the public benchmark's native duration unit and isolate setup-to-execution sensitivity.
- **Consequences:** Reproducibility and limitation disclosure improve; conclusions from real benchmarks describe sensitivity under transparent proxy assumptions. ABB claims will be limited to comparability and setup sensitivity, while Westermo provides the primary metadata-derived component structure. The implementation is in `src/setup_mapping.py`, `experiments/build_setup_mappings.py`, and `tests/test_setup_mapping.py`.

---

## DEC-06: Parameterized Synthetic Testbed Convention

- **Date:** 2026-11-30
- **Status:** Accepted
- **Context:** Public benchmarks lack native setup-component fields, so controlled experiments require transparent synthetic suites with known component structure and adjustable cost/fault parameters.
- **Decision:** Use a factorial synthetic generator with:
  1. Suite sizes $N=50,100,200$.
  2. Setup-to-execution ratios $0.25\times$, $1.0\times$, and $2.0\times$ median synthetic execution time.
  3. Sparse, medium, and dense component membership probabilities $0.05$, $0.15$, and $0.35$.
  4. Balanced, moderate, and skewed fault-potential distributions using Dirichlet concentrations $10$, $1$, and $0.15$.
- **Reproducibility:** Seeded NumPy RNG, one binary fault-mask sample per test, log-normal execution times, and per-component log-normal setup costs. Each suite guarantees at least one component per test.
- **Consequences:** Synthetic suites isolate setup ratio, sharing density, fault skew, and suite size in known-ground-truth experiments. They are sensitivity instruments, not claims about measured industrial distributions. The default seed is 42 and 81 suites are generated for the full factorial.

---

## DEC-07: Full-Permutation TCP with Time-Budget Post-Evaluation

- **Date:** 2026-11-30
- **Status:** Accepted (`ISS-03`)
- **Context:** The thesis may otherwise appear to switch between two scopes: ranking a complete test suite versus stopping execution after an elapsed-time budget.
- **Decision:** TCP always produces and evaluates a complete permutation (or Pareto candidate permutation) of all tests. A time budget does not truncate or modify the prioritizer's output; it is a post-prioritization evaluation cutoff.
- **Budget convention:** For comparability across approaches, create the 25%, 50%, and 75% budgets from the **unoptimized/baseline full-suite makespan**. The baseline sequence is the unprioritized Approach 1 sequence in the analytical example and will be the project's defined unprioritized baseline in experiments. Apply each absolute budget independently to every candidate permutation:
  1. `25%`: $B=0.25 \times M_{\mathrm{baseline}}$
  2. `50%`: $B=0.50 \times M_{\mathrm{baseline}}$
  3. `75%`: $B=0.75 \times M_{\mathrm{baseline}}$
- **Count rule:** A test contributes to `Recall@Budget` only when its complete step cost fits at or below $B$, preserving actual cumulative sequence-dependent setup cost. Tests whose step crosses the cutoff are not partial-credit items.
- **Metrics:** `APFDc` summarizes normalized detection across the complete permutation. `Recall@Budget` (and `Faults@Budget`) applies the three cutoffs to the same complete permutation. Makespan is the complete-permutation metric.
- **Consequences:** Chapter 1 remains a full-suite TCP objective; Chapter 4 reports full-suite makespan/APFDc and bounded-horizon recall consistently. No algorithm is allowed to return a partial suite as its prioritized result.

---

## DEC-08: Test-to-Test Blocking Dependencies Outside Current Scope

- **Date:** 2026-11-30
- **Status:** Accepted (`ISS-04`)
- **Context:** A test-selection discussion can mention that a failed test may block later tests, but the selected public datasets and the proposed cost model do not provide executable dependency graphs or consistently observed block/skip outcomes. Adding precedence constraints without such evidence would make the Chapter 4 experiments speculative and would require handling both static prerequisites and failure-dependent dynamic blocking.
- **Decision:** Scope the current research to test prioritization under no explicit test-to-test blocking constraints:
  1. Every candidate is a complete permutation of the full test suite; no test is omitted or reordered because a predecessor has failed.
  2. The NSGA-II permutation representation, crossover, and mutation do not model prerequisite edges or repair invalid permutations.
  3. Historical `pass/fail/invalid` outcomes remain the fault-detection data used to calculate ranking objectives and metrics. An outcome that is literally `blocked` or `skipped` is not treated as a fault result unless a repository-supported definition is later introduced.
  4. Dynamic blocking (`Test A` fails, therefore `Test B` and `Test C` are not executed) is not evaluated in the baseline or proposed methods.
- **Future extension:** Static or failure-dependent dependencies may be added after native or reproducibly derived dependency data is available. The extension would require a formal graph model, explicit semantics for blocked and skipped tests, constraint-aware permutation initialization/crossover/mutation or repair, and a redefinition of suite completion and recall metrics.
- **Consequences:** The thesis can reconcile the earlier blocking example by presenting it as operational motivation rather than an in-scope constraint. RQ1-RQ3 remain focused on sequence-dependent setup cost and fault detection; public-dataset coverage is consistent with the available black-box execution, duration, and verdict fields.

---

## DEC-09: Remove NLP from the Research Implementation and Thesis Method

- **Date:** 2026-11-30
- **Status:** Accepted (`ISS-05`)
- **Context:** The original proposal discussed using natural-language processing to extract setup preconditions from proprietary hearing-aid Word/Excel documents. That source type is now outside scope (`DEC-01`), and the selected public benchmarks already expose structured fields or test identifiers sufficient for deterministic setup-component mappings. Introducing NLP would add data-extraction uncertainty, proprietary-doc handling, and a new evaluation error source without addressing RQ1-RQ3 more effectively.
- **Decision:** Remove NLP entirely from the current research design and software requirements:
  1. Westermo component membership is derived deterministically from structured fields: canonical `wordNNNN` tokens in `path`, `system`, and `parameters`.
  2. ABB component membership is derived deterministically from numeric test identifiers using fixed modulo proxy clusters.
  3. Synthetic suites are generated directly from known component-assignment probabilities; no document parsing or NLP model is used.
  4. Historical execution duration and verdict fields remain the only empirical test-level inputs; no source-code coverage or text-extraction model is required.
- **NLP boundary:** NLP may be mentioned only as an explicitly rejected or future-work alternative. It is not a Chapter 3 software component, Chapter 4 data-preparation step, dependency, or experimental variable in this dissertation.
- **Consequences:** Chapter 3 remains lean, Chapter 4 can describe a reproducible structured-data pipeline, and thesis limitations can distinguish real metadata-derived mapping (Westermo), proxy augmentation (ABB), and known-ground-truth simulation (synthetic). Replacing NLP with deterministic mapping prevents proprietary-document preprocessing from becoming an unstated prerequisite for replication.

---

## DEC-10: Rolling-Origin, Session-Level Westermo Evaluation
- **Date:** 2026-12-06
- **Status:** Accepted
- **Context:** The original Westermo setup mapping collapsed the full execution history by `tid`, then retained the first observed rig and parameter values. In the raw data, 347 of 361 `tid` values occur on multiple rigs and 227 have multiple parameter values, so that table is not a recorded nightly suite and can mix future outcomes into ranking inputs.
- **Decision:** Make a chronological, session-level Westermo evaluation the primary Westermo result:
  1. **Evaluation unit:** One nightly session identified by `(jid, system)`. Each `oid` is a schedulable execution instance, preserving repeated `tid` values with distinct parameter configurations. Sample five eligible sessions per rig at evenly spaced chronological positions; eligibility requires at least 50 recorded outcomes and at least one earlier completed actionable nightly outcome for the same rig and release.
  2. **Ranking inputs:** Use only actionable (`result` 0 or 1) nightly outcomes that completed strictly before the target session start, on the same rig and release. Estimate failure rate and median runtime hierarchically: exact `(tid, parameters)`, then `tid` across parameters, then rig/release history. Neither target outcomes nor later outcomes contribute to predictors.
  3. **Target evaluation:** Preserve all recorded outcomes in the selected session and their recorded order as the unoptimized baseline. Use the target `oduration` for realized sequence costs; only `result == 1` is a detected failing test, while invalid/unmappable outcomes remain in the sequence and are not counted as failures. The data has no distinct fault identities.
  4. **Setup assumptions:** Rebuild components from each outcome's own `path`, `system`, and `parameters`. Low/medium/high component setup cost remains 0.25/1/2 times the median runtime of preceding actionable outcomes for that same rig/release; it is a modeled sensitivity parameter, not a measured Westermo setup duration.
  5. **Optimization protocol:** Run the existing six approaches for each selected session and setup regime with ten seeds (42–51), population 20, and 20 generations for both NSGA-II variants. Both use OX crossover ($p=0.9$) and inversion mutation ($p=1/N$); per-run algorithm runtime and operator settings are written to the raw output.
  6. **Legacy baseline:** Retain the original pooled test-ID mapping and experiment outputs unchanged as a separately labeled exploratory comparison; do not describe them as measurements from a real nightly suite.
- **Consequences:** The rolling evaluation aligns the benchmark unit with Westermo's recorded sessions and prevents target/future outcome leakage. The five-session-per-rig sample is reproducible but not a census of all nightly sessions; broader claims require expanding the sample. Results measure failing-test detection, not distinct-fault detection.

---

## DEC-11: Revised Westermo-Primary Experimental Protocol, Feature Derivation & Setup Regimes
- **Date:** 2026-12-06
- **Status:** Accepted (Supersedes `DEC-05` / `DEC-10` parameters for redo experiments)
- **Context:** Audit of `EXP-01`–`EXP-03` and `westermo_rolling` revealed four issues requiring an experiment redo:
  1. `src/cost_nsga2.py` re-initialized `np.random.default_rng(seed)` inside `_do()` on every generation (freezing crossover/mutation choices) and used `pop_size=20, n_generations=20` from unseeded random starts, causing `cost-aware-nsga2` to be dominated by `setup-greedy` and worse than the recorded Westermo sequence on makespan.
  2. `src/baselines.py` `setup_greedy` placed `ids.index` before `-fault_map` in tie-breaking (ignoring fault potential on ties).
  3. Pooled evaluations (`exp01_public`) sorted by `tid`/`Name` and leaked future verdicts; ABB `Name % 16` scrambled real cycle locality (`3–5%` consecutive reuse vs `51–62%` for `Name // 100`).
  4. Per-component setup scaling (`0.25x / 1.0x / 2.0x`) multiplied by component count caused suite-level setup/execution ratios to drift up to `3.21x` (Westermo) and `17.94x` (dense synthetic).
- **Decision:** Redo the primary empirical evaluation centered on **Westermo** with real recorded sequences and derived configuration features:
  1. **Primary Evaluation Scope (`Westermo`):** Evaluate per `(system, jid)` session using **nightly tests only (`sessiontype == 'N'`)** on the **main branch (`rel == 'M'`)**, bound strictly to each physical system's valid/mappable subset (`result in {0, 1}`, excluding `result == 3` unmappable and `result == 2` invalid).
  2. **Unique Tests per Session:** Keep only unique tests per session by taking the **final run with valid `{0, 1}` result** (filtering out retries/non-SUT failures). *(Implementation note: verify `tid` vs `(tid, parameters)` deduplication explicitly during data prep; `N & rel=M` valid rows contain `472,447` rows, `365,246` unique `(system, jid, tid)`, and `471,813` unique `(system, jid, tid, parameters)`.)*
  3. **Temporal Split & Baseline Inputs:** Use **recent sessions** for evaluation (noting the full Westermo log spans **546 days / ~1.5 years**, `1970-02-01` to `1971-08-02`, so evaluate over the final ~6–12 months after an earlier warm-up window) and derive fault potential and baseline execution duration (`oduration` filtered for `result in {0, 1}`) strictly from **earlier historical data**.
  4. **Derived Westermo Hardware & Config Features:**
     - **Hardware Topology & Capability Profile (`sys_profile`):** Group executions by `system` (`system11`–`system96`); infer relative hardware capability constraints from `result == 3` (unmappable) records and `path`/`parameters` prefixes (e.g., serial port, topology size, protocol/firewall features).
     - **Test Functional & Configuration Signature (`cfg_signature`):** Parse `path` hierarchy (`wordNNNN` module/protocol/feature tokens) and `parameters` strings to cluster tests requiring similar device roles, port states, or protocol/interface configurations.
  5. **Setup-to-Execution Cost Regimes:** Evaluate across **low (`0.2x`), mid (`1.0x`), and high (`5.0x`)** reconfiguration-to-execution cost ratios relative to test execution time (normalized per configuration switch so suite-level overhead matches the target regime).
  6. **Optimization & Baselines:** Fix `src/cost_nsga2.py` RNG progression and `setup_greedy` tie-breaking; run Cost-Aware NSGA-II (maximize early fault detection `APFDc`, minimize total reconfiguration & makespan cost) with adequate search budget and heuristic seeding against clear baselines across multiple sessions: original recorded execution order (`ostarted`), `random`, single-objective greedy (`fault-greedy`, `setup-greedy`), and multi-objective (`cost-unaware-nsga2`).
- **Consequences:** Prior `EXP-01`–`EXP-03`, the initial `westermo_rolling`, and the first `EXP-04` outputs remain archived as diagnostic runs. Use the corrected prior-only `EXP-04` outputs under `DEC-12` as the primary Westermo evidence for Chapter 4.3.

---

## DEC-12: Prior-Only Setup Calibration and Pareto-Candidate Scoring
- **Date:** 2026-12-08
- **Status:** Accepted (refines `DEC-11` and the first `EXP-04` run)
- **Context:** The first `EXP-04` implementation calibrated setup costs using target-session observed runtimes and `EXP-02` selected Pareto candidates using realized target metrics. Those values are only available after the session and therefore cannot represent an operational, pre-execution decision.
- **Decision:**
  1. Calibrate suite-level setup costs from prior-history predicted runtimes along the recorded order; never use target-session durations to derive setup-cost values.
  2. Run prioritizers and calculate each candidate's predicted makespan, APFDc, and Recall using only the same prior-history predicted runtimes and failure potentials.
  3. For each per-seed, per-metric comparison, select the candidate by its corresponding prior-estimate score (minimum predicted makespan or maximum predicted APFDc/Recall), then evaluate that selected sequence using target-session outcomes and durations.
  4. Label these as separate objective-specific selections, not a single combined-utility or deployed policy. A fixed operating preference/threshold requires separate predeclared validation.
- **Consequences:** The revised `EXP-04` outputs distinguish prior-only candidate selection from realized evaluation. Target durations and verdict values do not enter setup-cost or candidate-score calculations. The existing `DEC-11` final-valid-run filter still uses target result codes to define retrospectively evaluated instances; this benchmark curation is not a deployable pre-execution test-suite selection mechanism.

---

## DEC-13: Pure Westermo + Setup-Model Augment Scope for Chapters 3 and 4
- **Date:** 2026-12-15
- **Status:** Accepted (supersedes `DEC-04` and `DEC-06` for the thesis evaluation scope)
- **Context:** Under `DEC-11` and `DEC-12`, the primary empirical evaluation shifted to chronological Westermo `(system, jid)` sessions with deterministic configuration-based setup augments (`cfg_signature`, `sys_profile`) and prior-only `0.2x / 1.0x / 5.0x` calibration. ABB Robotics (`Name mod 16`) lacked native setup metadata and was never re-run under `DEC-11`/`DEC-12`, and synthetic suites rely on assumed generative distributions rather than real industrial CI logs.
- **Decision:**
  1. Focus the dissertation methodology (`CHAPTER 3`) and proposed work (`CHAPTER 4`) purely on the **Westermo Test Results Dataset** with its setup-model augmentations.
  2. Retain a concise justification in `CHAPTER 3` (`Section 3.2` and `Section 3.3`) explaining why ABB Robotics, synthetic testbeds, and software-only benchmarks (`Google GSDTSR`, `SDC-Scissor`, `SIR`, `Defects4J`) were considered and excluded from the evaluation.
  3. Archive earlier ABB and synthetic code/results in the repository without referencing them as active evaluation benchmarks in the thesis text.
