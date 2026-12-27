# WORKLOG — Research & Engineering Lab Notebook

> **Format:** Reverse-chronological (newest on top). Keep each entry factual: only record code changes, commands run, and directly observed outputs.

---

## 2026-12-27 | `[L4-Thesis]` `THS-02G` - Automated UTM Formatting & Structural Overhaul of Dissertation DOCX
- **What was done:**
  - Audited [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx) against [`docs/utm_thesis_guidelines_2023.md`](./docs/utm_thesis_guidelines_2023.md) and [`thesis/UTM-Thesis-Template-v5-2026-Reference.dotx`](./thesis/UTM-Thesis-Template-v5-2026-Reference.dotx).
  - Because the original `.docx` was locked by Microsoft Word (`PermissionError`), generated the formatted dissertation cleanly at [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling_UTM_Formatted.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling_UTM_Formatted.docx) while preserving all OOXML namespaces (`mc:Ignorable`, media, styles, and citations).
  - Applied 12 automated UTM compliance fixes:
    1. **Front matter & mixed-mode wording:** Updated Statement of Award (`A dissertation submitted...`), `PSZ 19:16` (`DECLARATION OF DISSERTATION`, restored missing word `research` in library clause), Supervisor Declaration (`dissertation`, `in terms of`), Author's Declaration, and Acknowledgement; removed stray template placeholder `School of Education` above `Faculty of Computing`.
    2. **Pagination & Odd-Page breaks:** Removed erroneous `pgNum start=1` section break after `TABLE OF CONTENTS`, restored continuous `lowerRoman` numbering across all preliminary lists (`ACKNOWLEDGEMENT`–`LIST OF SYMBOLS`), set Arabic `start=1` on `CHAPTER 1`, enforced `Odd Page` breaks on `CHAPTER 1`–`5` and `REFERENCES`, and normalized all 26 section margins (`5.0 × 3.25 cm` Front Cover; `2.5 × 3.25 cm` portrait; `3.25 × 2.5 cm` landscape; `1.25 cm` footer).
    3. **Abstract & preliminary lists:** Standardized `ABSTRACT` to `Abstract 1.5 line` matching `ABSTRAK`; rebuilt `LIST OF ABBREVIATIONS` (`40` alphabetically sorted active entries; removed unused `CR`/`ID`/`NLP`/`TC`, fixed `LS-GDA`); replaced dummy physics `LIST OF SYMBOLS` with `14` real dissertation symbols grouped into Roman and Greek letters; removed fake template placeholder `LIST OF APPENDICES`.
    4. **Chapter-based captions & cross-references:** Converted all `17` table captions (`Table 2.1`–`Table 4.7`) and `4` figure captions (`Figure 3.1`, `Figure 4.1`–`Figure 4.3`) to official UTM `STYLEREF 1 \s` + `SEQ ... \* ARABIC \s 1` + tab format with `Caption for Table/Figure` vs `2 lines` styles, updated `27` `REF` fields + `3` hardcoded table references, repaired `6` broken dead bookmarks + `1` mis-pointed Section `2.6` bookmark, and removed stray empty caption paragraphs.
    5. **Tables, equations, body spacing & references:** Stripped misplaced `CaptionforTable`/`Para2lines`/`Para4lines` styles from all `17` data tables, enabled `w:tblHeader` repeat headers + `w:cantSplit` + centered `10–11 pt` cell text; aligned equation numbers `(4.1)`–`(4.7)` right with `Equation No.` and centered `4` worked `APFDc` equations; standardized Section `1.7` to `Paragraph (Itemize)`, enforced `Para 4 lines` before headings and `Para 2a`/`Para 4a` after floats/equations, enabled `widowControl` on `Normal`; reordered Section `4.2.5` so `Table 4.7`, `Figure 4.2`, and `Figure 4.3` follow their first text mentions; updated `REFERENCES` heading to ALL CAPS and configured `Bibliography` style to UTM Sec. `4.2` (single-spaced within entry, double-spaced between entries, `1.27 cm` hanging indent, justified, `12 pt` Times New Roman); normalized stray font overrides (`Times-Bold`) and 5 spelling/typo outliers; enabled `w:updateFields=true` in `word/settings.xml`.
- **Verification:**
  - Ran full OOXML & UTM compliance verification script on the output `.docx`: **0 failures** (`37` XML/rels parts parsed cleanly, all `mc:Ignorable` prefixes intact, `21/21` captions valid, `0` empty captions, `0` broken `REF` bookmarks, `17/17` data tables cleaned with `tblHeader`, `7/7` equation tables right-aligned, `26` sections verified).

## 2026-12-27 | `[L4-Thesis]` `THS-02G` - Convert UTM Thesis Writing Guidelines (2023) PDF & Extract v5-2026 Word Template Formatting Specs
- **What was done:**
  - Read all 71 pages of [`thesis/Thesis-Guideline-18.10.2023-1-1.pdf`](./thesis/Thesis-Guideline-18.10.2023-1-1.pdf) (text layer across pages 1–71 plus visual inspection of merged tables, binding cover diagrams, equation/footnote examples, and front-matter/chapter layout annotations on pages 11–14, 23–24, 33–37, 51–52, 57–60, and 69–70).
  - Inspected the XML structure (`document.xml`, `styles.xml`, `numbering.xml`, headers/footers) of [`thesis/UTM-Thesis-Template-v5-2026-Reference.dotx`](./thesis/UTM-Thesis-Template-v5-2026-Reference.dotx) (`20` sections, exact Word style hierarchy, `Para 2 lines`/`Para 4 lines`/`Para 2a`/`Para 4a`, `Heading 1`–`4`, `Caption for Figure`/`Table`, `Figure Centre`, `Quotation`/`Quotation Ref`, borderless `1x2` equation table, `w:tblHeader` repeated-header tables, `Odd Page` section breaks, landscape `3.25 cm` T/B × `2.5 cm` L/R margins, and `TOC`/`SEQ`/`STYLEREF` field codes).
  - Created [`docs/utm_thesis_guidelines_2023.md`](./docs/utm_thesis_guidelines_2023.md) combining a Master's Mixed-Mode quick-reference cheat sheet, full conversion of Chapters 1–5 and Appendices A–S, the extracted `UTM-Thesis-Template-v5-2026-Reference.dotx` Word style/layout reference, and a pre-submission compliance checklist.
  - Linked [`docs/utm_thesis_guidelines_2023.md`](./docs/utm_thesis_guidelines_2023.md) across [`AGENTS.md`](./AGENTS.md) (Sections 4 & 7), [`TASKBOARD.md`](./TASKBOARD.md) (`THS-02`), and [`docs/thesis_document_inventory.md`](./docs/thesis_document_inventory.md) so all future sessions inherit both the UTM 2023 guidelines and the v5-2026 Word template conventions.
- **Verification:**
  - Verified every section (`1.1`–`5.2.3`), appendix (`Appendix A`–`Appendix S`), and template XML style/section property is captured, including minor PDF/template errata notes (Fig. 2.1 truncated `+ laminate`, Fig. 2.2 PhD RGB `R92G0B3` vs `#5C001F`, Sec. 3.17(i) landscape margin wording resolved by template Sec. 14 `3.25 cm` T/B × `2.5 cm` L/R, page 50 full-text ETD suffix, and Ch. 1 template caption style mismatch).

## 2026-12-26 | `[L4-Thesis]` `THS-02E` - Generate Section 4.2.5 Matplotlib Figures & Rewrite Preliminary Findings Prose
- **What was done:**
  - Audited Section `4.2.5` of [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx) against [`results/westermo_exp04_prior_only/exp01_raw_results.csv`](./results/westermo_exp04_prior_only/exp01_raw_results.csv), [`results/westermo_exp04_prior_only/exp01_summary.csv`](./results/westermo_exp04_prior_only/exp01_summary.csv), [`results/westermo_exp04_prior_only_exp02/exp02_summary.csv`](./results/westermo_exp04_prior_only_exp02/exp02_summary.csv), and [`results/exp05_pareto_knee/exp05_summary.csv`](./results/exp05_pareto_knee/exp05_summary.csv), confirming all `Table 17` and Chapter 3 alignment details while flagging the stale `Table 15` reference and missing runtime/`Recall@Budget` framing.
  - Created [`experiments/generate_ch4_2_5_figures.py`](./experiments/generate_ch4_2_5_figures.py) and generated two UTM-styled (`Times New Roman`, `#042433`) SVG + 300 DPI PNG figures directly from the verified CSV outputs:
    1. [`thesis/ch4_pareto_selection_example.png`](./thesis/ch4_pareto_selection_example.png) (`.svg`): real Westermo Pareto front (`system64`, `jid2832`, high `5.0x`, seed `47`, `N = 183`) visually showing `minimum-predicted-makespan`, `geometric-knee`, `nearest-ideal`, and `maximum-predicted-apfdc` in both normalized `[0, 1]` and actual prior-predicted coordinates.
    2. [`thesis/ch4_westermo_tradeoff_summary.png`](./thesis/ch4_westermo_tradeoff_summary.png) (`.svg`): 3-panel trade-off map (`0.2x`, `1.0x`, `5.0x`) plotting mean normalized makespan (`n = 450`) against mean realized `APFDc` (`n = 400`) for all six approaches and the four `cost-aware-nsga2` selection policies.
  - Rewrote Section `4.2.5` in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) (`5` paragraphs, `682` prose words) in the author's natural tone, covering Python execution and runtime feasibility (`0.4289 s` mean, `1.1692 s` max), `unoptimized` vs. `random` rationale, Section `3.5` link explaining the four Pareto selection rules, Figure 3/Table 17/Figure 4 findings, honest makespan headroom, and next-semester continuation including full `Recall@25%/50%/75%` analysis.
- **Verification:**
  - Executed `.\.venv\Scripts\python.exe experiments\generate_ch4_2_5_figures.py` (exit code `0`) and visually inspected both 300 DPI PNGs to confirm zero label collisions and accurate coordinates.
  - Python verification script on `docs/drafts/ch4_proposed_work.md` confirmed `5` paragraphs, `682` prose words, `0` em-dashes, `0` en-dashes, and `0` semicolons across the full file.

## 2026-12-25 | `[L4-Thesis]` `THS-02D` - Generate Section 3.5 Experimental Design and Procedure Flow Diagram
- **What was done:**
  - Reviewed Section `3.5` of [`thesis/Chapter3_Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Chapter3_Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx) and matched the visual conventions of the existing `thesis/*.svg` UTM dissertation figures (`Times New Roman`, `#042433` strokes, compact landscape proportions).
  - Created [`experiments/generate_ch3_5_flow_diagram.py`](./experiments/generate_ch3_5_flow_diagram.py) and generated a concise 3-stage, 6-step flow diagram in both [`thesis/experimental_design_and_procedure_flow.svg`](./thesis/experimental_design_and_procedure_flow.svg) and [`thesis/experimental_design_and_procedure_flow.png`](./thesis/experimental_design_and_procedure_flow.png): Stage A (`1. Filter and Sample` -> `2. Clean and Order`), Stage B (`3. Prior Inputs & Setup` -> `4. Multi-Seed Execution` -> `5. Prior-Only Selection`), Stage C (`6. Realized Target Scoring`), plus a right-side dashed bypass corridor illustrating held-out target truth (`oduration`, `result=1`) bypassing Stage B to prevent leakage.
- **Verification:**
  - Executed `.\.venv\Scripts\python.exe experiments\generate_ch3_5_flow_diagram.py` (exit code `0`) and visually inspected the rendered 300 DPI PNG to confirm clean spacing, zero overlapping connectors, and concise readability.

## 2026-12-24 | `[L4-Thesis]` `THS-02E` - Audit `.docx` Chapter 4 & Tighten `ch4_proposed_work.md` for Preliminary-Results Scope
- **What was done:**
  - Audited [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx) across Chapters 3 to 5 (`Ch. 3`: `3,386` words, `Ch. 4`: `3,931` words across ~14 pages) and identified Chapter 3/4 duplication (`4.2.1`, `4.2.3`, `4.2.4`), over-detailed preliminary sections (`4.2.5` at `1,218` words, `4.2.6` at `917` words with a 22-row `Table 15`), and `.docx` transcription typos (`A(T_1)` in Eq. 4.2, `p(T_i)` collision in `R(T_i) = E(T_i) + p(T_i)`, `Ci` in Eq. 4.4, `i=1` union index, `AFPDc`, `"cross-benchmark validation"`, stacked `4.2` heading).
  - Tightened [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) (`4.1` and `4.2.1`–`4.2.6`) to eliminate Chapter 3 repetition, remove inline `src/`/`tests/` file-path clutter, condense the 5-test analytical proof while preserving `Table 12`–`Table 14`, and pivot `Table 15` into a compact 7-row cross-regime mean summary suited to a Phase 1 preliminary-results chapter.
  - Read the author's handwritten Chapters 1 to 3 in the `.docx` to calibrate natural tone and cadence (`thesis-style-rewriter`), then rewrote [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) in the author's simpler, direct explanatory style with explicit upfront declarations for every technical term (`unified test record`, `fault potential`, `target leakage`, `complete permutation`, `assumption A1`, `makespan`, `APFDc`, `permutation encoding`, `bi-objective optimization`, `Pareto front`, `heuristic seeding`, `prior-only candidate selection`, `complete-step fit rule`, `normalized makespan`, `Holm-significant`), and removed unused one-off symbols (`E(T_i)`, `\rho(T_i)`, `D(c)`, `A2`) from Section `4.2.2`.
  - Trimmed Section `4.2.3` in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) to remove Chapter 3.4 NSGA-II repetition (`1` paragraph, `155` words focused strictly on fitness adaptation and operator alignment) and shifted the `1,350`-run computational feasibility and Pareto-front size paragraph into Section `4.2.6` (`5` prose paragraphs, `638` words) right before the next-semester follow-up roadmap (`0` em-dashes, `0` en-dashes, `0` semicolons).
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) under `THS-02E`.
- **Verification:**
  - Python verification script on `docs/drafts/ch4_proposed_work.md` confirmed `2,844` prose words (`3,234` total including `Table 11`–`Table 15`, down from `3,931` in the `.docx`), `0` em-dashes, `0` en-dashes, `0` semicolons, and `0` legacy/code-path/AI-cliché tokens.

## 2026-12-16 | `[L3-Algo]` / `[L4-Thesis]` `EXP-06` & `THS-02F` - Log Balanced Trade-Off ("Bang-for-Buck") Metrics for Next Semester
- **What was done:**
  - Ran diagnostic Python checks on [`results/westermo_exp04_prior_only/exp01_raw_results.csv`](./results/westermo_exp04_prior_only/exp01_raw_results.csv) and [`results/exp05_pareto_knee/exp05_realized_metrics.csv`](./results/exp05_pareto_knee/exp05_realized_metrics.csv) across the `40` detection-eligible Westermo sessions to evaluate how best to quantify balanced makespan-versus-`APFDc` trade-off performance next semester.
  - Confirmed that a naive raw `realized_apfdc / normalized_makespan` ratio only ranks `nearest-ideal` (`0.6212`) and `geometric-knee` (`0.6113`) above `fault-greedy` (`0.5917`) in the `5.0x` high regime, because unequal numeric spreads (`0.96–1.35` vs `0.50–0.79`) implicitly overweight `APFDc` in `0.2x` and `1.0x`.
  - Verified three scale-fair multi-objective evaluation methods where `cost-aware-nsga2` already leads across all three setup regimes (`low / medium / high`):
    1. **Per-suite min-max normalized Euclidean distance to Utopia `(0, 1)` (`d_utopia`, lower is better):** `nearest-ideal` (`0.3851 / 0.4025 / 0.3868`) and `geometric-knee` (`0.4305 / 0.4393 / 0.4261`) rank #1 and #2 in every regime, ahead of `fault-greedy` (`0.5220 / 0.5304 / 0.5310`), `setup-greedy` (`0.5548 / 0.6005 / 0.6450`), `unoptimized` (`0.6149 / 0.6266 / 0.6483`), `cost-unaware-nsga2` `nearest-ideal` (`0.9253 / 0.9485 / 0.9528`), and `random` (`1.1763 / 1.1830 / 1.1801`).
    2. **2D realized Hypervolume (`HV`, ref `(2.0, 0.0)`, higher is better):** `cost-aware-nsga2` achieves `0.8192 / 0.8067 / 0.8257`, beating `fault-greedy` (`0.7319 / 0.6310 / 0.5169`), `setup-greedy` (`0.5546 / 0.5242 / 0.5180`), `unoptimized` (`0.5057 / 0.5027 / 0.4989`), `cost-unaware-nsga2` (`0.6137 / 0.4399 / 0.2532`), and `random` (`0.4348 / 0.2913 / 0.1342`).
    3. **Makespan-capped (`predicted_normalized_makespan <= 1.05x`) prior-only selection:** keeps mean realized makespan at `1.0337 / 1.0313 / 1.0226` while lifting mean realized `APFDc` to `0.7012 / 0.6160 / 0.6295` (`Recall@50%`: `0.7831 / 0.6595 / 0.6871`).
  - Kept all current semester report files unchanged and recorded `EXP-06` + `THS-02F` bullets in [`TASKBOARD.md`](./TASKBOARD.md) for next-semester implementation, `pytest` coverage, and inclusion in Chapters `3.6` and `4.3`–`4.5`.

## 2026-12-16 | `[L4-Thesis]` `THS-03` / `DEC-13` - Draft Short Interim Chapter 5 Placeholder
- **What was done:**
  - Read the current Word report [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx) across Chapters 1 to 5 and identified outdated proposal-era text in Chapter 5 (`5.1` future-tense proposal framing, `5.2` `"simulation based dataset... inspired by medical device testing"`, and `5.3` `"test steps and CR analysis"`).
  - Created and refined [`docs/drafts/ch5_conclusion.md`](./docs/drafts/ch5_conclusion.md) retaining the user's original 4-paragraph layout and sentence phrasing across `5.1 Research Outcomes` (`2` paragraphs), `5.2 Contributions to Knowledge` (`1` paragraph), and `5.3 Future Works` (`1` paragraph), while updating content to match Chapters 1 to 4.2 (`A1` active-rig isolation, `cost-aware-nsga2`, `45` Westermo `N` + `M` sessions across `0.2x`/`1.0x`/`5.0x`, prior-only Pareto compromise selection, next-semester tuning/preference-policy continuation, and longer-term HiL/dependency/requirements extensions).
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) under `THS-03`.
- **Verification:**
  - Python check on `docs/drafts/ch5_conclusion.md` confirmed `4` prose paragraphs (`370` prose words), `0` em-dashes, `0` en-dashes, `0` semicolons, and `0` forbidden legacy terms (`medical`, `hearing`, `CR`, `test steps`, `NLP`, `Excel`, `ABB`, `synthetic`).

## 2026-12-16 | `[L4-Thesis]` `THS-02E` / `DEC-13` - Draft Section 4.2.6 (Preliminary Empirical Findings and Expected Outcomes)
- **What was done:**
  - Audited all `Table 15` summary cells and `EXP-01`/`EXP-02`/`EXP-05` preliminary findings directly against [`results/exp05_pareto_knee/exp05_summary.csv`](./results/exp05_pareto_knee/exp05_summary.csv), [`results/exp05_pareto_knee/exp05_realized_metrics.csv`](./results/exp05_pareto_knee/exp05_realized_metrics.csv), [`results/westermo_exp04_prior_only/exp01_summary.csv`](./results/westermo_exp04_prior_only/exp01_summary.csv), and [`results/westermo_exp04_prior_only_exp02/exp02_statistical_tests.csv`](./results/westermo_exp04_prior_only_exp02/exp02_statistical_tests.csv).
  - Corrected one double-rounded cell in `Table 15` (`Medium 1.0x`, `nearest-ideal` mean realized `APFDc`: `0.65784965... -> 0.6578` instead of `0.6579`) and clarified the two-sided direction split on `(low, cost-unaware-nsga2, apfdc)` (`30/40` wins favoring `cost-aware-nsga2` and `1/40` favoring the baseline among `31` Holm-significant differences).
  - Replaced the Section `4.2.6` scaffold and authoring instructions in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) with finalized prose and `Table 15`, covering verified prior-only Westermo strengths, compromise behavior (`geometric-knee` vs. `nearest-ideal`, `636 / 1,350` or `47.1%` agreement), honest headroom vs. `unoptimized` and `setup-greedy` under `20 x 20`, and the next-semester continuation roadmap.
  - Marked `4.2.6` as `DONE` in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) and marked `THS-02E` complete in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:**
  - Pandas CSV audit confirmed `n = 450` makespan rows and `n = 400` realized `APFDc` rows per `(setup_regime, policy)` pair, exact four-decimal rounding across all `21 x 4 = 84` `Table 15` cells, and exact `EXP-02` Holm-significant win/loss counts across all `3,075` pairwise comparisons.
  - Python punctuation and length check confirmed `6` prose paragraphs (`750` prose words, `1,122` total words including `Table 15`) in Section `4.2.6`, with `0` em-dashes, `0` en-dashes, and `0` semicolons across the full file.

## 2026-12-16 | `[L4-Thesis]` `THS-02E` / `DEC-13` - Draft Section 4.2.5 (Analytical Verification and Small-Suite Proof)
- **What was done:**
  - Verified the five-test analytical proof (`T1` to `T5`, `C1 = 14 min`, `C2 = 14 min`, `C3 = 10 min`), step traces for Approaches 1 to 3, post-hoc `30 min` and `25%/50%/75%` cutoffs, and exhaustive `120`-permutation Pareto front (`24` minimum-makespan orders at `65 min`, `3` non-dominated Pareto sequences) against [`tests/test_analytical_proof.py`](./tests/test_analytical_proof.py) and [`docs/analytical_proof_sec4_3.md`](./docs/analytical_proof_sec4_3.md).
  - Replaced the Section `4.2.5` scaffold and authoring instructions in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) with finalized prose and `Table 12` through `Table 14`.
  - Updated the Chapter 4 progress tracker in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) and `THS-02E` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:**
  - Ran `.\.venv\Scripts\pytest.exe tests\test_analytical_proof.py -q`: **45 passed in 0.23s**.
  - Exhaustive Python check confirmed `24` permutations at the `65 min` minimum makespan and `3` exact Pareto-optimal sequences under both unrounded and four-decimal `APFDc`.
  - Python punctuation and length check confirmed `7` prose paragraphs (`991` prose words, `1,365` total words including `Table 12`–`Table 14`) in Section `4.2.5`, with `0` em-dashes, `0` en-dashes, and `0` semicolons across the full file.

## 2026-12-16 | `[L4-Thesis]` `THS-02E` / `DEC-13` - Refine Section 4.2.1 Prefix Wording and Draft Section 4.2.4
- **What was done:**
  - Replaced code-template `rig:<system>` and `parameter:<parameters>` placeholders in Section `4.2.1` (`Table 11` and paragraph 4) of [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) with plain academic phrasing describing source-prefixed `wordNNNN` path tokens, physical rig identifier (`system`), and configuration `parameters`.
  - Verified prior-only Pareto front extraction and compromise selection rules (`geometric-knee`, `nearest-ideal`, degenerate/no-clear-knee guards) against [`src/pareto_selection.py`](./src/pareto_selection.py).
  - Replaced the Section `4.2.4` scaffold and authoring instructions in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) with finalized prose introducing `Figure 3` (Steps 1 to 7), clarifying the strict boundary between prior-only optimization/selection (Steps 1 to 6) and post-selection realized scoring (Step 7), and distinguishing endpoint rules from Pareto compromise rules.
  - Updated the Chapter 4 progress tracker in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) and `THS-02E` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:**
  - Python check confirmed removal of `rig:<` / `parameter:<` in Section `4.2.1`, `3` prose paragraphs (`317` prose words, `411` total words including `Figure 3`) in Section `4.2.4`, and `0` em-dashes, `0` en-dashes, and `0` semicolons (`0` em-dashes and `0` semicolons across the full file).

## 2026-12-16 | `[L4-Thesis]` `THS-02E` / `DEC-13` - Draft Section 4.2.3 (Cost-Aware NSGA-II Algorithm Design)
- **What was done:**
  - Verified `cost-aware-nsga2` implementation details in [`src/cost_nsga2.py`](./src/cost_nsga2.py) and `cost-unaware-nsga2` contrast in [`src/baselines.py`](./src/baselines.py), plus `1,350`-run Westermo runtime and Pareto front counts directly from `results/westermo_exp04_prior_only/exp01_raw_results.csv`.
  - Replaced the Section `4.2.3` scaffold and authoring instructions in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) with finalized prose covering bi-objective minimization $(\text{TotalTime}(L), -\text{APFD}_c(L))$, permutation encoding/repair/deduplication, `OX (0.9)` and `inversion (1/N)` operators, persistent seeded RNG, heuristic seeding (`unoptimized`, `setup-greedy`, `fault-greedy`), contrast with `cost-unaware-nsga2`, and verified `1,350`-run Westermo computational feasibility (`0.4289 s` mean, `0.4083 s` median, `1.1692 s` max across `N = 56` to `398` tests).
  - Updated the Chapter 4 progress tracker in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) and `THS-02E` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:**
  - CSV audit on `results/westermo_exp04_prior_only/exp01_raw_results.csv` confirmed `1,350` runs, `N = 56` to `398`, `3` to `20` Pareto solutions per run (`12.0` median, `12.54` mean), and wall-clock runtime `0.4289 s` mean, `0.4083 s` median, `1.1692 s` max.
  - Python punctuation and length check confirmed `4` paragraphs and `427` words in Section `4.2.3`, with `0` em-dashes, `0` en-dashes, and `0` semicolons (`0` em-dashes and `0` semicolons across the full file).

## 2026-12-16 | `[L4-Thesis]` `THS-02E` / `DEC-13` - Update Chapter 4 Outline & Handoff Context for New Window
- **What was done:**
  - Updated the Chapter 4 outline and live progress table at the top of [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) under `DEC-13` (pure Westermo + setup-model augments): marked `4.1`, `4.2` bridge, `4.2.1` (`Figure 2`, `Table 11`), and `4.2.2` (`Eq. (4.1)`–`Eq. (4.4)`) as `DONE`, and queued `4.2.3`, `4.2.4` (`Figure 3`), `4.2.5` (`Table 12`–`Table 14`), and `4.2.6` (`Table 15`) as the remaining subsections to draft.
  - Updated `Section 3 (Data & Scope Policy)` in [`AGENTS.md`](./AGENTS.md) and `THS-02E` in [`TASKBOARD.md`](./TASKBOARD.md) to reflect `DEC-13` so any new conversation window automatically inherits the Westermo-only thesis scope.
- **Verification:**
  - Verified `0` em-dashes and `0` semicolons in `docs/drafts/ch4_proposed_work.md`, and confirmed Word `.docx` numbering continuity (`Chapter 3` ends at `Figure 1` and `Table 10`, so `Chapter 4` uses `Figure 2`–`Figure 3` and `Table 11`–`Table 15`).

## 2026-12-15 | `[L4-Thesis]` `DEC-13` / `THS-02E` - Align Chapter 2 Gaps/Table 5, Refine Ch. 3 & 4.1, and Draft Section 4.2.2
- **What was done:**
  - Audited report progress across the Word `.docx` (`Chapters 1`–`4`) and Markdown drafts (`docs/drafts/ch2_literature_review.md`, `ch3_methodology.md`, `ch4_proposed_work.md`).
  - Updated [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md): added explicit `Table 1` caption line, fixed `2.5.3` heading level, aligned `2.6.3 Gap 3` to chronological setup-regime sensitivity on Westermo (matching Chapter 1 `RO3` and `DEC-13`), fixed the duplicated `G2` row and `G3` wording in `Table 5`, and cleaned minor grammar typos.
  - Refined [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md): added explicit `3.1`–`3.7` section numbers matching Word's outline numbering, restored the full multi-bullet `Figure 1` Activities/Outcome diagram matching `artifacts.pptx` under `DEC-13` Westermo-only scope, and tightened ABB arbitrary-identifier-proxy exclusion phrasing, singular dataset reference, standalone setup sum wording, and Section `3.7` bridge to Chapter 4.
  - Finalized Section `4.1` and the Section `4.2` bridge, and drafted Section `4.2.2` (Sequence-Dependent Hardware Setup Cost Model, Equations `(4.1)`–`(4.4)`, symbol definitions, and `A1` active-rig isolation + folded-teardown justifications) in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md).
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) under `THS-02E`.
- **Verification:**
  - Ran Python punctuation check across `ch2_literature_review.md`, `ch3_methodology.md`, and `ch4_proposed_work.md`: `0` em-dashes and `0` semicolons in all three files (`524` words in Section `4.2.2`).

## 2026-12-15 | `[L4-Thesis]` `DEC-13` / `THS-02E` - Align Chapters 3 and 4 to Pure Westermo + Setup Augments
- **What was done:**
  - Recorded `DEC-13` in [`DECISIONS.md`](./DECISIONS.md) focusing Chapters 3 and 4 purely on the Westermo dataset and its setup-model augmentations (`cfg_signature`, `sys_profile`, `0.2x`/`1.0x`/`5.0x` calibration).
  - Updated [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) (`Figure 1`, Sections `3.1`–`3.5`, `3.7`, and `Table 6`) to remove ABB Robotics and synthetic testbeds as active evaluation benchmarks while keeping a concise explanation in Sections `3.2`–`3.3` of why ABB, synthetic suites, and software-only datasets were considered and excluded.
  - Updated [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) (`Global Guardrails`, `4.2.1` prose/`Figure 2`/`Table 11`, `4.2.2` notes, and `4.2.6` findings/roadmap) to reflect the Westermo-only scope.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:**
  - Python punctuation check confirmed `0` em-dashes and `0` semicolons in both `docs/drafts/ch3_methodology.md` and `docs/drafts/ch4_proposed_work.md`.

## 2026-12-15 | `[L4-Thesis]` `THS-02E` - Draft Section 4.2.1 (Unified Data Pipeline and Black-Box Schema)
- **What was done:**
  - Replaced the Section `4.2.1` scaffold and authoring instructions in [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) with finalized prose introducing `Figure 2` and `Table 11`.
  - Documented the unified black-box schema `(test_id, A(T_i), R(T_i), p(T_i))` and `S(c)` across Westermo (`N` + `M`, `cfg_signature`, `sys_profile`, three-level prior-only fallback, `0.2x`/`1.0x`/`5.0x` calibration, and retrospective final-valid-run disclosure), ABB Robotics (`Name mod 16` proxy clusters), and the `81` synthetic factorial suites.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) under `THS-02E`.
- **Verification:**
  - Ran Python check on Section `4.2.1` and `docs/drafts/ch4_proposed_work.md`: `742` words in Section `4.2.1` (including `Figure 2` and `Table 11`), `0` em-dashes, and `0` semicolons across both Section `4.2.1` and the full file.

## 2026-12-14 | `[L4-Thesis]` `THS-02E` - Draft Chapter 4 (`4.1`–`4.2`) Frame, Pre-Verified Content, and Cheaper-Model Guide
- **What was done:**
  - Created [`docs/drafts/ch4_proposed_work.md`](./docs/drafts/ch4_proposed_work.md) scoped strictly to `4.1` (Introduction) and `4.2` (`4.2.1`–`4.2.6` Proposed Work, Analytical Verification, Preliminary Findings, and Expected Next-Semester Outcomes), continuing sequential dissertation numbering from Chapter 3 (`Figure 2`–`Figure 3`, `Table 11`–`Table 15`, `Eq. (4.1)`–`Eq. (4.4)`).
  - Included Global Guardrails (`DEC-01`–`DEC-12`, zero em-dashes, zero semicolons, high-school/diploma-level English), a ready `4.1` framework draft, Mermaid architecture/flow diagrams, verified equations `(4.1)`–`(4.4)`, the verified 5-test analytical proof (`tests/test_analytical_proof.py`), `EXP-04` prior-only runtime and `EXP-02`/`EXP-05`/`EXP-03` preliminary findings, and section-by-section `[INSTRUCTIONS FOR CHEAPER MODEL]` blocks.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) to reflect completion of `THS-02D` and the `THS-02E` scaffold milestone.
- **Verification:**
  - Ran `.\.venv\Scripts\pytest.exe tests\test_analytical_proof.py -q`: **45 passed in 0.15s**.
  - Verified runtime and summary numbers directly against `results/westermo_exp04_prior_only/exp01_raw_results.csv`, `results/westermo_exp04_prior_only_exp02/exp02_summary.csv`, `results/exp05_pareto_knee/exp05_summary.csv`, `results/exp05_pareto_knee/exp05_realized_metrics.csv`, and `results/synthetic_sensitivity/synthetic_factor_effects.md`.
  - Ran Python punctuation check on `docs/drafts/ch4_proposed_work.md`: `316` lines, `4,884` words, `0` em-dashes, and `0` semicolons.

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Synchronize Chapter 3 Markdown with the Written DOCX
- **What was done:**
  - Read the actual Chapter 3 text and tables from [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx).
  - Replaced the prior scaffold and authoring instructions in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) with the written methodology chapter.
  - Preserved the report's current table numbering for Tables 6–10, the six-phase framework, prior-only Westermo procedure, synthetic sensitivity design, and statistical validation protocol.
- **Verification:** Confirmed the Markdown contains the Introduction, Research Framework, Dataset and Tools Overview, Proposed Method and Baselines, Experimental Design and Procedure, Evaluation Metrics and Statistical Validation, and Summary sections.

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Finalize Section 3.7 Chapter Summary
- **What was done:**
  - Replaced the Section 3.7 framework draft marker and authoring instructions in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) with finalized summary prose.
  - Summarized the six-phase black-box methodology across Sections 3.2 through 3.6 and bridged to `CHAPTER 4`.
  - Recorded Section 3.7 as complete under `THS-02D` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:** Python check on Section 3.7 confirmed `129` words, `0` em-dashes, and `0` semicolons (`0` em-dashes and `0` semicolons across the entire file).

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Draft Section 3.6 Evaluation Metrics and Statistical Validation
- **What was done:**
  - Replaced the Section 3.6 authoring scaffold and instruction block in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) with final methodology prose introducing `Table 3.5`.
  - Documented makespan, normalized makespan, sequence-aware `APFDc`, post-hoc `Recall@25%/50%/75%` (complete-step fit rule), and wall-clock runtime, plus the `3,075`-comparison `EXP-02` matrix (`135` makespan suites and `120` detection suites across `5` baselines), Wilcoxon signed-rank vs. Mann-Whitney U tests, Holm step-down correction, Vargha-Delaney $\hat{A}_{12}$, deterministic-baseline power limits, zero-failure exclusion, and rig/history dependence caveats.
  - Recorded Section 3.6 as complete under `THS-02D` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:** Python check on Section 3.6 confirmed `4` paragraphs, `295` prose words, `0` em-dashes, and `0` semicolons (`0` em-dashes and `0` semicolons across the entire file).

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Draft Section 3.5 Experimental Design and Procedure
- **What was done:**
  - Replaced the Section 3.5 authoring scaffold and instruction block in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) with final methodology prose.
  - Walked through Steps 1 to 7 of the chronological Westermo `N` and `M` experimental procedure (`45` sessions, `9` rigs, `8,558` raw instances, `8,276` unique valid instances, `5` zero-failure sessions, `40` detection-eligible sessions, `99.5%` exact prior history, `0.2x / 1.0x / 5.0x` regimes, `135` suites, `10` seeds `42` to `51`, `24,142` raw rows, `1,350` Pareto fronts), clearly separating prior-only selection from post-selection realized scoring (`DEC-12`), disclosing the retrospective final-valid-run filter, and distinguishing objective-specific endpoints from geometric-knee and nearest-ideal compromise rules (`EXP-05`).
  - Added a concise closing paragraph on the secondary `81`-suite synthetic sensitivity matrix (`EXP-03`).
  - Recorded Section 3.5 as complete under `THS-02D` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:** Python check on Section 3.5 confirmed `6` paragraphs, `528` words, `0` em-dashes, and `0` semicolons.

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Draft Section 3.4 Proposed Method and Baselines
- **What was done:**
  - Replaced the Section 3.4 authoring scaffold and instruction block in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) with final methodology prose.
  - Described the black-box test representation, Exclusive Active-Rig Isolation with Folded Teardown assumption, complete-permutation scope, cost-aware NSGA-II encoding and operators, heuristic seeding, and the five baseline approaches.
  - Clarified that test-to-test blocking dependencies and NLP extraction remain outside scope.
- **Verification:** Section 3.4 final prose contains 6 paragraphs. The pre-verified `Table 3.3` and `Table 3.4` remain unchanged.

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Draft Section 3.3 Dataset and Tools Overview
- **What was done:**
  - Replaced the Section 3.3 scaffold and authoring instructions in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) with final prose for the primary Westermo benchmark, secondary ABB benchmarks, synthetic factorial testbed, and software and hardware environment.
  - Kept the chronological Westermo protocol, prior-only ranking boundary, deterministic component mapping, proxy and synthetic limitations, and verified package versions visible in the existing tables.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) to record Section 3.3 as complete under `THS-02D`.
- **Verification:** Section 3.3 prose contains 378 words across five paragraphs, with zero em-dashes, zero semicolons, and no prohibited data-source or text-extraction references.

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Finalize Section 3.2 Research Framework
- **What was done:**
  - Replaced the Section 3.2 draft marker and authoring instructions in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) with final framework prose around `Figure 3.1`.
  - Explained the phase-to-objective mapping and justified benchmark selection, permutation NSGA-II, prior-only Pareto candidate selection, and non-parametric statistical validation.
  - Recorded the completed Section 3.2 subtask under `THS-02D` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:** Checked that Section 3.2 contains all four required methodological justifications, matches the DEC-12 prior-only rule, and contains no em-dashes or semicolons.

## 2026-12-14 | `[L4-Thesis]` `THS-02D` - Restructure Figure 3.1 Activities and Outcomes
- **What was done:**
  - Updated `Figure 3.1` in [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) to show six phase panels, each with distinct Activities and Outcome boxes and arrows showing the handoff between phases.
  - Kept the content aligned with the prior-only setup calibration and Pareto-candidate selection protocol.
  - Added the diagram structure to the Section 3.2 authoring guidance and recorded this completed item under `THS-02D` in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:** Checked that all six phases contain both Activities and Outcome labels, the phase handoffs are ordered, and no em-dashes or semicolons were introduced in the updated diagram or note.

## 2026-12-13 | `[L4-Thesis]` `THS-02D` - Reorganize Chapter 3 Draft into Option A (`3.1`–`3.7`)
- **What was done:**
  - Reorganized [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) into the agreed 7-section Option A structure (`3.1 Introduction`, `3.2 Research Framework`, `3.3 Dataset and Tools Overview`, `3.4 Proposed Method and Baselines`, `3.5 Experimental Design and Procedure`, `3.6 Evaluation Metrics and Statistical Validation`, `3.7 Chapter Summary`).
  - Kept ready framework drafts for `3.1`, `3.2` (with `Figure 3.1` and MQF 7 justifications), and `3.7`, renumbered pre-verified `Table 3.1`–`Table 3.5` in order of appearance, and updated cheaper-model authoring instructions for `3.3`–`3.6`.
  - Updated `THS-02D` description in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:** Python punctuation check confirmed `0` em-dashes and `0` semicolons across the entire file.

## 2026-12-13 | `[L4-Thesis]` `THS-02D` - Draft Chapter 3 Framework & Cheaper-Model Authoring Guide
- **What was done:**
  - Read Chapters 1, 2, and existing Chapter 3 from [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx), plus [`thesis/UTM-Thesis-Template-v5-2026-Reference.dotx`](./thesis/UTM-Thesis-Template-v5-2026-Reference.dotx) headings and verified reports/code (`DEC-01`–`DEC-12`, `DAT-01`–`DAT-04`, `EXP-04`, `EXP-05`, `requirements.txt`).
  - Created [`docs/drafts/ch3_methodology.md`](./docs/drafts/ch3_methodology.md) aligned with the UTM template structure (`3.1`, `3.1.1`, `3.1.1.1`, `3.2`, `3.3`): includes global guardrails, drafted framework prose for `3.1`, `3.1.1` (with `Figure 3.1` Mermaid diagram and MQF 7 justifications), and `3.3`, pre-verified tables `Table 3.1`–`Table 3.5`, and section-by-section cheaper-model expansion instructions for Activities A–E and Section `3.2`.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) under `THS-02D`.
- **Verification:** Python punctuation check confirmed zero em-dashes and zero semicolons in all drafted Chapter 3 prose, tables, and `Figure 3.1` diagram labels. Running `.\.venv\Scripts\pytest.exe -q` encountered a collection `ImportError` in `tests/test_westermo_pipeline.py` (`deduplicate_session`), so no test pass count was claimed in Chapter 3 Section `3.2`.

## 2026-12-13 | `[L4-Thesis]` `THS-02C` - Replace Chapter 2 Draft with DOCX Chapter Text
- **What was done:**
  - Read the Chapter 2 block from [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx).
  - Replaced the draft, authoring-guide, and instruction text in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) with the written Chapter 2 prose and tables extracted from the DOCX.
  - Preserved Chapter 2 section structure and converted the Word headings and table rows into Markdown.
- **Verification:** Confirmed the Markdown contains 2.1 through 2.7 headings and the four comparative/research-gap tables, with no remaining draft instructions or replacement-character markers.

## 2026-12-13 | `[L4-Thesis]` `THS-02C` - Draft Sections 2.6 and 2.7 (Research Gaps & Chapter Summary)
- **What was done:**
  - Replaced the Section 2.6 instruction block in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) with plain-language prose detailing three explicit research gaps (`G1`–`G3`) mapped to `RQ1`–`RQ3` and `RO1`–`RO3` (`Table 2.5`), replacing semicolons in `Table 2.5` with commas.
  - Replaced the Section 2.7 instruction block with a concise Chapter 2 summary paragraph transitioning directly to Chapter 3.
  - Marked `THS-02C` complete in [`TASKBOARD.md`](./TASKBOARD.md).
- **Verification:** Python check reported `389` words for Section 2.6 prose (`411` words including `Table 2.5`) and `174` words for Section 2.7, with `0` em-dashes and `0` semicolons in both sections.

## 2026-12-13 | `[L4-Thesis]` `THS-02C` - Draft Section 2.5 (Limitations of Existing Approaches)
- **What was done:**
  - Replaced the Section 2.5 instruction block in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) with plain-language prose covering three evidence-backed limitations: order-independent/static cost assumptions, lack of native setup-cost benchmarks and sensitivity controls, and single-objective bias versus unselected multi-objective Pareto fronts.
  - Kept Option A (pure literature review) framing by avoiding Chapter 3 ratios (`0.2x / 1.0x / 5.0x`) and keeping citations strictly within the Verified Reference Pack and existing draft.
- **Verification:** Python check on Section 2.5 prose reported `387` words, `0` em-dashes, and `0` semicolons.

## 2026-12-13 | `[L4-Thesis]` `THS-02C` - Draft Section 2.4 (Comparative Analysis, Option A)
- **What was done:**
  - Replaced the Section 2.4 instruction block in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) with four plain-language paragraphs introducing `Table 2.3` and `Table 2.4`.
  - Per user preference (Option A: pure literature review), removed the `"Present Study (Cost-Aware NSGA-II)"` row from `Table 2.3`, removed Chapter 3 specifics (`0.2x/1.0x/5.0x`, synthetic factorial suites, `sys_profile`, `cfg_signature`) from Section 2.4 and `Table 2.4`, and framed `Table 2.4` suitability neutrally (`High` / `Moderate` / `Low`) without semicolons.
  - Kept citations strictly within the Verified Reference Pack and existing draft, with zero fabricated Chapter 4 results.
- **Verification:** Python check on Section 2.4 prose reported `392` words, `0` em-dashes, and `0` semicolons.

## 2026-12-13 | `[L4-Thesis]` `THS-02C` - Sync Chapter 2 Markdown with Latest `.docx`
- **What was done:**
  - Extracted Chapter 2 from the latest `Cost-Aware-...Modeling.docx` (saved `2026-12-13 01:02`).
  - Synced Sections `2.1` and `2.3.1` in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) to match the user's edited wording in the Word document (while preserving markdown math `$A(T_i)$` / `$A(T_i) \setminus A(T_{i-1})$` and keeping both `Spieker et al. (2017)` and `Strandberg et al. (2017)` properly separated in `Table 2.1`).
- **Issues flagged in `.docx` (not overwritten):** Table 1 merges `Spieker et al. (2017)` with `Strandberg et al. (2017)`'s SuiteBuilder/Westermo row; minor typos (`Table .`, `AFPDc`, `syntactic`, `APDF`, `and intuitive`).

## 2026-12-12 | `[L4-Thesis]` `THS-02C` - Reorganize and Draft Section 2.3 + Add Writing Rules
- **What was done:**
  - Added Section 7 (*Thesis Writing Style Rules*) to [`AGENTS.md`](./AGENTS.md) and Global Instruction #5 in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md): no em-dashes, no semicolons, and simpler high-school/diploma-level prose while keeping proper technical terms.
  - Read and integrated details from the three provided PDFs (`2022_Felding`, `2017_Strandberg`, `2024_Torbunova`), added `Felding (2022)` to the Verified Reference Pack and Tables 2.1–2.2.
  - Checked the 5 extra citations from the old draft notes in the thesis `.docx` reference list: kept `Chen et al. (2023)`, `Garey & Johnson (1979)`, and `Caliebe et al. (2012)`; excluded `Kukolj et al. (2013)` (dated/weak fit) and held out `Majiran (2015)` pending author-name spelling verification (`Marijan`).
  - Rewrote Section 2.3 in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) as `2.3.1` (10-paper 2021–2025 overview), `2.3.2`–`2.3.4` (three focused thematic subsections), and `2.3.5` (Tables 2.1–2.2).
- **Verification:** Checked Section 2.3 with Python: `0` em-dashes, `0` semicolons, `3,141` words total (including tables). No code or `.docx` files modified.

## 2026-12-12 | `[L4-Thesis]` Plain-Language Revision of Chapter 2 Evaluation Metrics
- **What was done:**
  - Revised Section 2.2.2 in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) to remove sequence and cumulative-cost symbols while preserving the original APFD and APFDc discussion.
  - Added the Westermo nightly-testing finding reported by Strandberg et al. (2017): suites could run beyond 8 a.m., require manual stopping, and leave test systems in undefined states.
  - Replaced shorthand descriptions of the time-budget metrics with plain-language explanations:
    - Fault recall within the budget: the proportion of faults found before the time limit.
    - Faults found within the budget: the number of faults found before the time limit.
  - Retained the previous names, Recall at Budget and Faults at Budget, for technical clarity.
- **Verification:** Re-read the revised subsection for terminology, structure, and consistency with the full-suite and budget-cutoff convention. No code or experimental results changed.

## 2026-12-12 | `[L4-Thesis]` `THS-02C` - Draft Section 2.2 (Fundamentals of TCP)
- **What was done:**
  - Replaced the `2.2` instruction block in [`docs/drafts/ch2_literature_review.md`](./docs/drafts/ch2_literature_review.md) with full drafted prose for `2.2`, `2.2.1` (White-Box vs. Black-Box TCP Constraints), and `2.2.2` (Evaluation Metrics and Time-Budget Formulations).
  - Preserved all 12 references from the user's prior `2.1.1.1` text, formalized the opening phrasing, added the explicit real-time/hardware BTCP motivation, and integrated APFD, APFDc (noting its order-independent cost limitation), and Recall@Budget/Faults@Budget (`DEC-07`).
- **Verification:** Reviewed section structure, citations, and alignment with Chapter 2 guardrails. No experimental code or `.docx` files modified.

## 2026-12-12 | `[L4-Thesis]` `THS-02C` - Draft Chapter 2 Scaffold & Cheaper-Model Authoring Guide
- **What was done:**
  - Audited existing Chapter 2 in [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling_UPDATED.docx`](file:///c:/Users/Brenda/OneDrive/Documents/Dissertation/utm_cost_aware_tcp/thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling_UPDATED.docx) against current project scope (`DEC-01`–`DEC-12`, `EXP-04`, `EXP-05`) and the reference UTM Master's thesis structure (`2.1`–`2.8`, synthesis tables, Gap-to-RO mapping).
  - Created [`docs/drafts/ch2_literature_review.md`](file:///c:/Users/Brenda/OneDrive/Documents/Dissertation/utm_cost_aware_tcp/docs/drafts/ch2_literature_review.md) containing global guardrails, full Chapter 2 outline, drafted `2.1 Introduction`, section-by-section cheaper-model expansion instructions (`2.2`–`2.7`), pre-verified comparative tables (`Table 2.1`–`Table 2.5`, fixing `AFPDc` and `Torbunova et al., 2024` domain classification), and 12 verified APA references with DOIs/arXiv IDs.
- **Verification:** Created `docs/drafts/ch2_literature_review.md`, updated `THS-02C` note in [`TASKBOARD.md`](file:///c:/Users/Brenda/OneDrive/Documents/Dissertation/utm_cost_aware_tcp/TASKBOARD.md), and verified all new reference DOIs/venues. No experimental code or `.docx` files modified.

## 2026-12-10 | `[L4-Thesis]` Update Problem Background with Current Research Progress
- **What was done:**
  - Updated the Problem Background text in a separate copy of the current dissertation manuscript.
  - Retained the original literature framing, hardware reconfiguration examples, setup-cost impact, and black-box/source-change limitation.
  - Added the current public-benchmark scope, deterministic setup-component modeling, cost-aware NSGA-II implementation, baseline comparisons, setup-cost regimes, and prior-only 45-session Westermo evaluation context.
- **Artifact:** [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling_UPDATED.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling_UPDATED.docx)
- **Verification:** Reopened and saved the Word document copy successfully. The original locked manuscript was not overwritten.

## 2026-12-09 | `[L4-Thesis]` `THS-02A` - Working Thesis Shell Loop Started
- **What was done:**
  - Read the thesis task board, detailed task instructions, document inventory, and available thesis files.
  - Started `THS-02A` and recorded an explicit reuse-preservation decision: retain existing Chapters / sections `1.5`, `1.6`, and `1.7` in the working manuscript and revise them, rather than removing them during setup.
- **Planned THS-02A approach:**
  - Reuse the existing thesis `.docx` copy as the source baseline; keep the original untouched.
  - Create `thesis/Dissertation_II_Draft_Dec2026.docx` from the UTM template/reference approach and preserve the agreed current sections.
- **Verification:** Workspace tracking updated; no manuscript or experimental files changed.

## 2026-12-09 | `[L4-Thesis]` `SUP-01` - Supervisor Alignment Confirmed
- **What was done:**
  - Recorded supervisor confirmation of the dataset and scope pivot.
  - Closed [`SUP-01`](./TASKBOARD.md) and changed [`DEC-01`](./DECISIONS.md) from proposed/pending to accepted.
- **Confirmed scope:** Replace proprietary hearing-aid Excel data and NLP precondition extraction with public embedded benchmarks (Westermo, ABB Paint Control/IOF-ROL) augmented by controlled setup-time simulation, while retaining the approved thesis title.
- **Verification:** Workspace tracking updated; no experimental or thesis manuscript content changed.

## 2026-12-09 | `[L3-Algo]` `EXP-05` - Pareto Knee / Compromise Evaluation
- **What was done:**
  - Added [`src/pareto_selection.py`](./src/pareto_selection.py) for predicted-objective nondominance, min/max normalization, geometric-knee distance, nearest-ideal sensitivity, and degenerate-front handling.
  - Added [`experiments/analyze_exp05.py`](./experiments/analyze_exp05.py) and [`tests/test_exp05_pareto.py`](./tests/test_exp05_pareto.py) to process the DEC-12 prior-only EXP-04 raw CSV, score selected candidates on realized target metrics, compare them with objective endpoints and deterministic baselines, exclude zero-failure sessions from APFDc, and generate plots.
- **Observed output:**
  - Processed 1,350 `(session, regime, seed)` selections across 45 sessions, three regimes, and seeds 42–51.
  - All 1,350 fronts received a `knee` classification; no degenerate or no-clear-knee fronts were observed in this run. The geometric knee and nearest ideal agreed on 636 selections (47.1%).
  - Mean geometric-knee realized normalized makespan/APFDc was `1.0203/0.6474` low, `1.0488/0.6340` medium, and `1.0547/0.6452` high. Mean nearest-ideal realized values were `1.0187/0.6669`, `1.0526/0.6578`, and `1.0702/0.6656`, respectively.
  - Minimum-predicted-makespan remained lowest on mean makespan (`0.9993`, `0.9884`, `0.9554`); maximum-predicted-APFDc remained highest on mean realized APFDc (`0.7811`, `0.7850`, `0.7862`) but had higher mean makespan.
- **Interpretation boundary:** Neither knee method establishes a unique operational policy; the knee is a geometric summary under the normalized objective preference, and ideal-point selection is a sensitivity rule. Stability must be read across 45 rig/session samples and 10 seeds with shared chronological history, not as independent replicates.
- **Verification:** 4 focused EXP-05 tests passed. Full EXP-05 output contains 1,350 candidate selections, 9,450 realized policy rows, 1,350 Pareto plots, summary CSV, stability CSV, and report in [`results/exp05_pareto_knee/`](./results/exp05_pareto_knee/).

## 2026-12-09 | `[L3-Algo]` `EXP-05` - Add Pareto Knee/Compromise Evaluation Task
- **Task added:** Defined a follow-up to plot prior-only predicted makespan versus APFDc, normalize objectives per Pareto front, select a geometric knee with a nearest-to-ideal sensitivity check, and evaluate selected candidates on realized outcomes. The task compares the knee with objective-specific endpoints and deterministic baselines, handles zero-failure sessions, and requires stability/uncertainty reporting.
- **Method note:** A raw-axis crossing or “maximum” is not well-defined without objective normalization or a declared utility preference; the task explicitly avoids claiming a unique operational optimum without one.

## 2026-12-08 | `[L3-Algo]` `EXP-04` Prior-Only Setup Calibration & Candidate Scoring (`DEC-12`)
- **What was done:**
  - Changed [`experiments/run_westermo_rolling.py`](./experiments/run_westermo_rolling.py) to calibrate setup costs from prior-history predicted runtimes, and record prior-only predicted makespan, APFDc, and Recall for every candidate alongside realized target metrics.
  - Changed [`experiments/run_exp02.py`](./experiments/run_exp02.py) to select each per-seed candidate using the corresponding predicted metric, then evaluate that chosen candidate using realized target metrics. Results explicitly label objective-specific selections; this is not a single combined-utility rule.
  - Added focused tests proving that changing target outcomes/durations does not change setup calibration or predicted candidate scores, and that statistical comparisons report realized metrics for candidates selected by prior estimates.
  - Recorded [`DEC-12`](./DECISIONS.md) and updated the Chapter 4.3 task instructions.
- **Observed experiment output:**
  - Re-ran the complete 45-session / 9-rig matrix across low/mid/high setup regimes, seeds 42–51, population 20, and 20 generations: **24,142 raw rows**, 8,558 target outcomes, 5 zero-failure sessions.
  - EXP-02 produced **3,075 comparisons**: 135 makespan suites and 120 detection suites; all comparisons selected candidates using the `prior-estimate` basis.
  - When selecting by minimum predicted makespan, mean realized normalized makespan was `0.9993` low, `0.9884` medium, and `0.9554` high.
  - Among the 40 detection-eligible sessions, selecting by maximum predicted APFDc yielded mean realized APFDc `0.7806` low, `0.7850` medium, and `0.7862` high; corresponding mean normalized makespan was `1.0636`, `1.1984`, and `1.3429`. These are distinct objective-specific selections, not a single selected policy.
- **Interpretation boundary:** Setup calibration and candidate scores no longer use target durations/verdict values. The DEC-11 final-valid-run filter still uses target result codes to define the retrospectively evaluated instances, so this is not yet a full pre-execution suite-construction protocol. The results also do not establish which candidate an operator should choose when both objectives matter; a combined preference and held-out validation remain future work.
- **Verification:** Prior-only smoke run produced 297 rows. Focused tests: 18 passed. Full pytest suite: **135 passed, 13 warnings**. Output files: [`results/westermo_exp04_prior_only/`](./results/westermo_exp04_prior_only/) and [`results/westermo_exp04_prior_only_exp02/`](./results/westermo_exp04_prior_only_exp02/).
- **Next small loop:** Define and validate a predeclared combined selection policy (for example a time cap plus maximum predicted detection) on held-out sessions before making an operational trade-off claim.

## 2026-12-08 | `[L3-Algo]` `EXP-04` - Revised Westermo Multi-Session Experiments & Statistics
- **What was done:**
  - Restored the public Westermo repository at recorded commit `31ca0ab802fd2eecf3455c6622c2c18f5b3fe775` and extracted `test-results.csv`.
  - Added recorded-order, setup-greedy, and fault-greedy heuristic seeding to the cost-aware NSGA-II calls in [`experiments/run_westermo_rolling.py`](./experiments/run_westermo_rolling.py).
  - Ran the full DEC-11 matrix over 45 recent `(system, jid)` sessions across 9 rigs, three setup regimes (`0.2x`, `1.0x`, `5.0x`), seeds 42–51, population 20, and 20 generations.
  - Updated [`experiments/run_exp02.py`](./experiments/run_exp02.py) and [`tests/test_exp02_runner.py`](./tests/test_exp02_runner.py) so zero-failure target suites are excluded from APFDc/Recall comparisons but retained for makespan comparisons.
- **Observed experiment output:**
  - Full matrix: 24,434 result rows; 8,558 target outcome instances; 5 of 45 sessions had zero target failures.
  - Mean cost-aware normalized makespan across 45 sessions was 1.0275 low, 1.0744 medium, and 1.1054 high.
  - Mean APFDc was 0.5654 low, 0.5565 medium, and 0.5636 high after excluding zero-failure suites.
  - EXP-02 wrote 3,075 corrected statistical comparisons for 135 makespan suites and 120 detection suites.
  - Cost-aware vs. cost-unaware median Wilcoxon Holm-adjusted p-values were 0.009765625 for makespan and 0.009765625–0.03125 for detection/Recall metrics.
- **Interpretation boundary:** Results remain a chronological sampled run over 45 Westermo sessions, not a census. The setup costs are suite-level modeled sensitivity calibrations, and Pareto metric extremes are post-hoc summaries rather than an online candidate-selection rule.
- **Verification:**
  - Bounded one-session smoke run: 296 rows initially, heuristic-seeded smoke: 188 rows.
  - Full focused EXP-04 run: 44 passed.
  - Full pytest suite: 132 passed, 13 matplotlib deprecation warnings.
  - Outputs: [`results/westermo_exp04/`](./results/westermo_exp04/) and [`results/westermo_exp04_exp02/`](./results/westermo_exp04_exp02/).
- **Next small loop:** `THS-02F` populate Chapter 4.3 from the observed EXP-04 evidence tables.

## 2026-12-08 | `[L2-Data]` `DAT-06` - Westermo DEC-11 Session Pipeline
- **What was done:**
  - Added [`src/westermo_pipeline.py`](./src/westermo_pipeline.py) with `N` + `rel=M` filtering, final-valid-run deduplication by `(tid, parameters)`, result-3 `sys_profile` derivation, and `cfg_signature` derivation from path/parameter fields.
  - Updated [`experiments/run_westermo_rolling.py`](./experiments/run_westermo_rolling.py) to constrain target and prior-history rows to nightly main-branch data, select the final 365-day evaluation window, and expose profile/signature counts in the target manifest.
  - Added DEC-11 suite-level setup calibration in [`src/setup_mapping.py`](./src/setup_mapping.py), with low/mid/high ratios 0.2/1.0/5.0 relative to recorded execution cost.
  - Updated the rolling report text so it no longer describes legacy 0.25/1/2 per-component factors as the revised protocol.
- **Verification:**
  - Added focused pipeline, deduplication, profile, signature, and setup-calibration tests.
  - Focused suite: `18 passed`.
  - Full suite: `131 passed, 13 warnings` in 2.58 seconds.
  - Real-source smoke check could not run because `data/raw/westermo-test-results-dataset/data/test-results.csv` is absent from the current worktree. No fabricated dataset results were generated.
- **Next small loop:** `EXP-04` re-run the revised multi-session Westermo experiments after restoring/accessing the raw Westermo source.

## 2026-12-08 | `[L3-Algo]` `ALG-04` - Fix Optimizer RNG, Mutation, Seeding, and Baseline Tie-Breaking
- **What was done:**
  - Updated [`src/cost_nsga2.py`](./src/cost_nsga2.py) so sampling, crossover, and mutation use persistent NumPy RNG state initialized once per run instead of re-seeding inside each `_do()` call.
  - Changed the default mutation behavior to per-gene mutation probability; each test position is independently evaluated with `mutation_prob`, defaulting to `1 / n_tests`.
  - Added optional `heuristic_seeding` support for `unoptimized`, `setup-greedy`, and `fault-greedy`, plus `initial_sequences` for explicit initial permutations. Added a seeded permutation sampling operator that fills remaining population slots with random permutations.
  - Fixed [`src/baselines.py`](./src/baselines.py) setup-greedy tie-breaking to order by incremental cost, descending fault potential, then original suite position.
  - Added optimizer seeding, reproducibility, Pareto non-dominance, and setup-greedy tie tests.
- **Verification:**
  - Restored missing test dependencies with pinned manifest packages because the recorded `.venv` was absent.
  - Focused suite: `20 passed`.
  - Full suite: `127 passed, 13 warnings` in 5.36 seconds.

## 2026-12-06 | `[L1-Model]`/`[L3-Algo]` `DEC-11` - Experiment Audit & Revised Westermo Protocol
- **What was audited:**
  - Reviewed [`src/cost_nsga2.py`](./src/cost_nsga2.py), [`src/baselines.py`](./src/baselines.py), [`src/setup_mapping.py`](./src/setup_mapping.py), [`experiments/run_exp01.py`](./experiments/run_exp01.py), [`experiments/run_westermo_rolling.py`](./experiments/run_westermo_rolling.py), and saved results under [`results/`](./results/).
  - **Bugs & modeling mismatches identified:**
    1. `src/cost_nsga2.py` lines 254 and 274 re-initialize `rng = np.random.default_rng(seed)` inside `_do()` on every generation, freezing crossover/mutation choices, while `mutation_prob = 1/N` acts per individual rather than per gene. Combined with `pop_size=20, n_generations=20` and unseeded random initialization, `cost-aware-nsga2` was dominated by `setup-greedy` on ABB suites and worse than `unoptimized` on `westermo_rolling` makespan (`1.1232`–`1.3606`).
    2. `src/baselines.py` `setup_greedy` line 151 places `ids.index(test_id)` before `-fault_map[test_id]`, contradicting its docstring.
    3. ABB `Name % 16` proxy clusters had only `3.0%` (Paint Control) and `5.1%` (IOF/ROL) consecutive cluster reuse in real `Cycle` `Id` order, versus `61.5%` and `51.2%` for `Name // 100`.
    4. Per-component `0.25x / 1.0x / 2.0x` setup scaling drifted suite-level setup/execution ratios to `0.40x / 1.60x / 3.21x` (Westermo pooled) and up to `17.94x` ($N=200$ dense synthetic).
    5. In `results/westermo_rolling/target_sessions.csv`, `9` of `45` sampled sessions had `target_failures == 0`.
  - **Observed Westermo `N` + `rel='M'` dataset facts (`data/raw/westermo-test-results-dataset/data/test-results.csv`):**
    - Full span: `546` days (`1970-02-01` to `1971-08-02`).
    - `sessiontype == 'N'` & `rel == 'M'`: `487,510` rows across `2,874` `(system, jid)` sessions (`0`: `442,031`, `1`: `30,416`, `2`: `14,112`, `3`: `951`).
    - Valid `{0, 1}` rows: `472,447` (median `oduration = 79.0 s`), containing `365,246` unique `(system, jid, tid)` and `471,813` unique `(system, jid, tid, parameters)` entries; `2,076` sessions have $\ge 50$ unique `tid`s and $\ge 1$ failure across all 9 systems.
- **Documentation & plan updates:**
  - Recorded `DEC-11` in [`DECISIONS.md`](./DECISIONS.md), updated Section 6 in [`AGENTS.md`](./AGENTS.md), added `ALG-04`, `DAT-06`, and `EXP-04` while marking `THS-02F` blocked in [`TASKBOARD.md`](./TASKBOARD.md), and added a `DEC-11` notice and updated instructions in [`docs/thesis_task_instructions.md`](./docs/thesis_task_instructions.md).
- **Verification:** Read-only dataset/code inspections only; no source code or experiment CSVs modified.

## 2026-12-06 | `[L2-Data]` `DAT-05` - Westermo Chronological Session Evaluation
- **What was done:**
  - Added [`experiments/run_westermo_rolling.py`](./experiments/run_westermo_rolling.py) to evaluate nightly `(jid, system)` sessions with past-only ranking history. Each `oid` remains a separate outcome instance, preserving repeated tests and parameter variants.
  - Kept the pooled test-ID results as an exploratory baseline and documented the new protocol in `DECISIONS.md` (`DEC-10`) and the Westermo data reports.
  - Added [`experiments/compare_westermo_rolling.py`](./experiments/compare_westermo_rolling.py) for descriptive comparison, with explicit caveats about different suite definitions and failure labels.
- **Observed experiment output:**
  - Sampled 45 sessions (5 per each of 9 rigs), totaling 8,857 outcome instances: 8,041 passing, 472 failing, 215 invalid, and 129 unmappable.
  - Past-history coverage was 94.4% exact configuration, 0.3% same-test fallback, and 5.4% rig/release fallback.
  - EXP-01 wrote 15,230 rows across 135 session/regime suites in [`results/westermo_rolling/`](./results/westermo_rolling/); the run took 1,064.9 seconds with seeds 42–51, population 20, and 20 generations.
  - EXP-02 produced 3,375 statistical comparisons. Cost-aware NSGA-II had higher-than-baseline median normalized makespan in all three setup regimes (1.106 low, 1.252 medium, 1.327 high), including after selecting each seed's best realized-makespan Pareto candidate. This is not evidence of improvement on makespan for this sample.
  - The pooled/rolling comparison is descriptive only: pooled and rolling evaluations use different test instances, runtime summaries, and failure measures. Fixed deterministic-baseline comparisons also use one observation per suite.
- **Verification:** Full `pytest` suite passed (123 passed, 0 failed, 13 warnings). Comparison report refreshed with 18 rows.

## 2026-12-06 | `[L4-Thesis]` `THS-02` - Manuscript Audit, MQF 7 Gap Check & Task Plan
- **What was done:**
  - Inspected [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](./thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx), [`thesis/MECS Dissertation Proposal Form - Tan Seng Hooi.docx`](./thesis/MECS%20Dissertation%20Proposal%20Form%20-%20Tan%20Seng%20Hooi.docx), and [`thesis/UTM-Thesis-Template-v5-2026-Reference.dotx`](./thesis/UTM-Thesis-Template-v5-2026-Reference.dotx) against `DEC-01`–`DEC-09`, `EXP-01`–`EXP-03`, and the UTM ODL 2025 MQF 7 contribution rubric.
  - Created [`docs/thesis_task_instructions.md`](./docs/thesis_task_instructions.md) containing self-contained task briefs (`THS-02A` through `THS-02G`, `THS-03`) for Dec 6–20 execution by smaller/cheaper models.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) to break down `THS-02` into dated deliverables for the Dec 13 draft and Dec 20 final milestones.
- **Audit findings:**
  - Identified template demo headings (`1.5 Captions`, `1.6 Quotation`, `1.7 Equation`), outdated hearing-aid/Excel/CR/NLP sections in Chapters 3–4, flawed `Table 3` in old `4.3`, and missing `3.2 Tools and Platforms` and `4.3 Result and Discussion` content.
  - Mapped MQF 7 readiness: novelty in application/model/comparative benchmarking is satisfied by implemented code + `EXP-01`–`EXP-03`; main manuscript gaps are transferring `DECISIONS.md` justifications into Chapter 3 and adding critical reflection in `4.3` on `pop=20, gen=20` convergence trade-offs (`APFDc` vs. makespan).
- **Verification:** Documentation and planning update only; no source code or experiment outputs modified.

## 2026-12-02 | `[L3-Algo]` `EXP-03` - Synthetic Factor Sensitivity
- **What was done:**
  - Ran all 81 generated suites with 10 optimizer seeds (42-51), population 20, and 20 generations, covering the 3 suite sizes × 3 setup ratios × 3 sharing levels × 3 fault patterns.
  - Added [`experiments/analyze_synthetic_sensitivity.py`](./experiments/analyze_synthetic_sensitivity.py) to aggregate results by each factor level, normalize makespan against the unoptimized order, and report factor means and standard deviations for all six approaches.
  - Added [`tests/test_synthetic_sensitivity.py`](./tests/test_synthetic_sensitivity.py); clarified in [`data/synthetic/synthetic_testbed_report.md`](./data/synthetic/synthetic_testbed_report.md) that EXP-01/EXP-03 metrics use continuous fault-potential weights, not the generated binary fault mask.
- **Observed output:**
  - EXP-01 wrote 8,325 result rows to [`results/exp01_synthetic_full/exp01_raw_results.csv`](./results/exp01_synthetic_full/exp01_raw_results.csv).
  - Cost-aware NSGA-II mean makespan savings by suite size were 13.66% (50 tests), 8.43% (100), and 4.40% (200).
  - By setup ratio, mean savings were 5.14% (low), 9.63% (medium), and 11.73% (high).
  - By sharing level, mean savings were 7.58% (sparse), 9.24% (medium), and 9.68% (dense).
  - By fault pattern, mean APFDc was 0.544 (balanced), 0.598 (moderate), and 0.699 (skewed).
  - Summary report, CSV, and plot are in [`results/synthetic_sensitivity/`](./results/synthetic_sensitivity/).
- **Interpretation boundary:** The generated suites used generator seed 42. The 10 seeds vary optimizer randomness only; results show factor sensitivity under these generated assumptions, not measured industrial behavior.
- **Verification:** Full `pytest` suite passed (115 passed, 0 failed, 13 matplotlib warnings).

## 2026-11-30 | `[L3-Algo]` `EXP-02` - Statistical Significance and Effect Sizes
- **What was done:**
  - Added [`src/statistics.py`](./src/statistics.py) with two-sided paired Wilcoxon signed-rank tests, independent Mann-Whitney U tests, Vargha-Delaney $\hat{A}_{12}$, and Holm p-value adjustment.
  - Added [`experiments/run_exp02.py`](./experiments/run_exp02.py) to reduce each cost-aware Pareto front per seed to minimum makespan or maximum detection metric, match seed observations for stochastic baselines, and compare deterministic baselines independently.
  - Added [`tests/test_exp02_runner.py`](./tests/test_exp02_runner.py) for A12 direction, Wilcoxon/Holm edge behavior, Pareto seed reduction, paired/stochastic comparisons, and fixed-baseline comparisons.
- **Results:**
  - Generated [`results/exp02/exp02_statistical_tests.csv`](./results/exp02/exp02_statistical_tests.csv), [`results/exp02/exp02_summary.csv`](./results/exp02/exp02_summary.csv), and [`results/exp02/exp02_report.md`](./results/exp02/exp02_report.md).
  - Produced 900 suite-level comparisons across 36 suites, 5 baselines, and 5 metrics.
  - Random baseline comparisons: makespan/APFDc/Recall median paired p-values and Holm p-values were $0.001953125$ and $0.009765625$, with median $\hat{A}_{12}=1.0$ across all five metrics.
  - Cost-unaware NSGA-II comparisons: median makespan/APFDc $\hat{A}_{12}$ was $1.0$ and $0.02$ respectively; makespan differences were significant in all 36 suites, and APFDc differences were significant in 30 suites after Holm correction.
- **Verification:** Focused EXP-02 tests passed (4/4); full `pytest` suite passed (113 passed, 0 failed, 13 matplotlib warnings).
- **Next small loop:** `THS-03` draft Chapters 4.4 and 5 using the EXP-01/EXP-02 evidence tables.

## 2026-11-30 | `[L3-Algo]` `EXP-01` - Multi-Seed Public and Synthetic Experiments
- **What was done:**
  - Added [`experiments/run_exp01.py`](./experiments/run_exp01.py) to run unoptimized, fault-greedy, setup-greedy, random, cost-unaware NSGA-II, and cost-aware NSGA-II candidates across public and synthetic suites.
  - Added raw, seed-summary, aggregate-summary, and distribution-plot outputs for public and synthetic experiment matrices.
  - Added [`tests/test_exp01_runner.py`](./tests/test_exp01_runner.py) for synthetic/public loaders and required experiment metrics.
- **Experiment matrix:**
  - Public: Westermo, Paint Control, and IOF/ROL × low/medium/high setup regimes × 10 seeds (seed 42–51), population 20, 20 generations.
  - Synthetic: 27 N=50 suites covering the full setup-ratio × sharing-density × fault-skew factorial × 10 seeds (seed 42–51), population 20, 20 generations.
  - Public matrix produced 857 raw result rows in [`results/exp01_public/`](./results/exp01_public/).
  - Synthetic matrix produced 2,756 raw result rows in [`results/exp01_synthetic/`](./results/exp01_synthetic/).
- **Verification:** Full `pytest` suite passed: 109 passed, 0 failed, 13 matplotlib deprecation warnings.
- **Bounded smoke verification:** One synthetic suite produced 9 result rows; all three public benchmark families plus low/medium/high regimes produced 88 result rows in the public smoke run.
- **Next small loop:** `EXP-02` run statistical significance and effect-size tests over the EXP-01 seed results.

## 2026-11-30 | `[L3-Algo]` `ALG-03` - Cost-Aware NSGA-II
- **What was done:**
  - Added [`src/cost_nsga2.py`](./src/cost_nsga2.py) with seeded permutation encoding, OX and PMX crossover implementations, swap and inversion mutation, complete-permutation repair, sequence-dependent makespan minimization, negative-APFDc minimization (APFDc maximization), Pareto solutions, and runtime metadata.
  - Added [`tests/test_cost_nsga2.py`](./tests/test_cost_nsga2.py) covering all crossover/mutation combinations, complete unique permutations, reproducibility, objective metadata, and invalid operator selection.
- **Verification:** `.\.venv\Scripts\python.exe -m pytest -v` -> 106 passed, 0 failed, 13 warnings.
- **Runtime check:** $N=100$, population 50, 100 generations, seed 42 completed in 2.613 seconds and returned 9 Pareto solutions.
- **Next small loop:** `EXP-01` run multi-seed public-benchmark and synthetic experiments.

## 2026-11-30 | `[L3-Algo]` `ALG-02` - Baseline Prioritizers
- **What was done:**
  - Added [`src/baselines.py`](./src/baselines.py) with seeded complete-random permutations, descending fault-potential greedy ordering, and nearest-incremental-setup greedy ordering.
  - Added a standard cost-unaware permutation NSGA-II baseline using pymoo with OX crossover, inversion mutation, permutation repair, fixed per-test setup cost, runtime objective, and APFDc objective.
  - Added [`tests/test_baselines.py`](./tests/test_baselines.py) covering seeded reproducibility, complete permutations, greedy tie behavior, mapping/negative-cost errors, and NSGA-II result validity.
- **Verification:** `.\.venv\Scripts\python.exe -m pytest -v` -> 99 passed, 0 failed, 13 warnings.
- **Next small loop:** `ALG-03` implement the cost-aware NSGA-II permutation algorithm.

## 2026-11-30 | `[L3-Algo]` `ALG-01` — Cost Model and TCP Metrics
- **What was done:**
  - Added [`src/cost_model.py`](./src/cost_model.py) implementing Eq. (4.1)-(4.3): standalone/transition setup costs, per-test step costs, complete-permutation step costs, and total makespan.
  - Extended [`src/metrics.py`](./src/metrics.py) with standard APFD, cost-cognizant APFDc, absolute `Faults@Budget`, normalized `Recall@Budget`, and standard 25/50/75% baseline-relative budget helpers.
  - Added [`tests/test_cost_model.py`](./tests/test_cost_model.py) and expanded [`tests/test_metrics.py`](./tests/test_metrics.py) for 0-fault, 1-test, identical/disjoint/superset/subset component, mismatch, negative-value, empty-sequence, and budget edge cases.
- **Verification:** `.\.venv\Scripts\python.exe -m pytest tests/test_cost_model.py tests/test_metrics.py tests/test_analytical_proof.py -v` → 74 passed, 0 failed.
- **Next small loop:** `ALG-02` implement baseline prioritizers.

## 2026-11-30 | Dataset Documentation — Add Direct Westermo Link
- **What was done:**
  - Added the direct Westermo Test Results Dataset URL to the project [`README.md`](./README.md), [`data/raw/README.md`](./data/raw/README.md), and the local upstream [`data/raw/westermo-test-results-dataset/README.md`](./data/raw/westermo-test-results-dataset/README.md).
  - Recorded the cloned Westermo commit `31ca0ab802fd2eecf3455c6622c2c18f5b3fe775` in the raw data provenance README.
- **Verification:** Confirmed the repository remote and commit with `git remote get-url origin` and `git rev-parse HEAD` inside `data/raw/westermo-test-results-dataset/`.
- **Next small loop:** No thesis implementation change; continue from `ALG-01`.

## 2026-11-30 | `[L4-Thesis]` `THS-01` — Thesis Source Inventory
- **What was done:**
  - Added [`docs/thesis_document_inventory.md`](./docs/thesis_document_inventory.md) documenting the role of the initial dissertation draft, proposal form, and UTM reference template.
  - Updated [`AGENTS.md`](./AGENTS.md) to include [`thesis/`](./thesis/) in the workspace map.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) to place Chapter 1-4 completion under `THS-02` and keep `THS-02` in progress.
- **Document findings:**
  - The initial dissertation is a five-chapter draft with 756 paragraphs and 21 tables. It provides the main manuscript narrative and analytical proof, but contains earlier proprietary/NLP scope assumptions.
  - The proposal form records the dissertation title, title/aim/objectives, scope, and intended NSGA-II/Python/NLP strategy. NLP is historical and is removed by `DEC-09`.
  - The UTM `.dotx` template defines the five-chapter structure, front matter, formatting conventions, references, and appendix sections.
- **Chapter baseline:**
  - Chapter 1: partial draft.
  - Chapter 2: partial draft.
  - Chapter 3: partial methodology; needs final public/synthetic experiment protocol.
  - Chapter 4: analytical section exists; implementation and empirical results are incomplete.
  - Chapter 5: placeholder-level; deferred until RQ1-RQ3 evidence exists.
  - Estimated Chapter 1-4 manuscript progress: approximately 35-40%.
- **Verification:** Source inventory generated by inspecting the Word/DOTX ZIP XML structure. No thesis body text was changed.
- **Next small loop:** `ALG-01`, implementing and testing the cost model and metrics required to populate Chapter 4.

## 2026-11-30 | `[L1-Model]` `ISS-05` — Remove NLP Dependency
- **What was done:**
  - Added [`DEC-09`](./DECISIONS.md) to remove NLP from the implementation and thesis method.
  - Added [`docs/nlp_dependency_scope.md`](./docs/nlp_dependency_scope.md) with exact Chapter 3/4 replacement wording and scope boundaries.
  - Kept the implementation dependency-free of NLP: [`src/setup_mapping.py`](./src/setup_mapping.py) uses structured fields, regular expressions, and deterministic modulo partitioning.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) to mark ISS-05 complete.
- **Replacement scope:**
  - Westermo uses `path` word tokens, `system`, and `parameters`.
  - ABB uses numeric test-name modulo proxy clusters.
  - Synthetic suites generate known component memberships directly.
  - No proprietary Word/Excel document parsing is included in RQ1-RQ3 or the software requirements.
- **Verification:** `.\.venv\Scripts\python.exe -m pytest tests/test_setup_mapping.py -v` → 8 passed, 0 failed.
- **Next small loop:** `ALG-01` implement the cost model, metrics, and unit tests.

---

## 2026-11-30 | `[L1-Model]` `ISS-04` — Test-to-Test Blocking Dependency Scope
- **What was done:**
  - Added [`DEC-08`](./DECISIONS.md) to explicitly exclude test-to-test blocking and precedence constraints from the current research scope.
  - Defined that all algorithms produce complete permutations, even if a historical execution outcome is fail/invalid/pass.
  - Marked ISS-04 complete in [`TASKBOARD.md`](./TASKBOARD.md).
- **Scope result:**
  - The "if Test A fails, Test B and C are blocked" example is operational context from earlier thesis wording, not a required NSGA-II constraint.
  - Static or failure-dependent blocking is deferred as future work requiring dependency data and constraint-aware permutation semantics.
  - No current code or public dataset was changed because neither native dependencies nor a reproducible block/skip field is available.
- **Verification:** Documentation consistency check: DEC-08, TASKBOARD, and WORKLOG agree on scope; no cost equations or metric implementations changed.
- **Next small loop:** `ISS-05` remove or replace NLP dependency in Ch. 3 and Ch. 4.

---

## 2026-11-30 | `[L1-Model]` `ISS-03` — Full-Permutation vs. Time-Budget Scope
- **What was done:**
  - Added [`DEC-07`](./DECISIONS.md) to define TCP as producing/evaluating a complete permutation, with time budgets used only as post-prioritization cutoffs.
  - Standardized 25%, 50%, and 75% cutoffs as fractions of the unoptimized/baseline full-suite makespan.
  - Added [`src/metrics.py`](./src/metrics.py) with baseline-relative budget generation and full-step recall-at-budget calculation.
  - Added full-permutation/budget scope text to [`docs/analytical_proof_sec4_3.md`](./docs/analytical_proof_sec4_3.md).
  - Added 25/50/75% recall assertions to [`tests/test_analytical_proof.py`](./tests/test_analytical_proof.py) and focused metric edge tests in [`tests/test_metrics.py`](./tests/test_metrics.py).
- **Scope result:**
  - The 30-minute toy cutoff remains a concrete illustrative budget; it is not the algorithm scope.
  - The three standard experimental budgets are 26.75, 53.50, and 80.25 minutes for the analytical example, derived from the Approach 1 makespan of 107 minutes.
- **Verification:** `python -m pytest tests/test_metrics.py tests/test_analytical_proof.py -v` → 53 passed, 0 failed.
- **Next small loop:** `ISS-04` decide test-to-test blocking dependencies.

---

## 2026-11-30 | `[L2-Data]` `DAT-04` — Parameterized Synthetic Testbed Generator
- **What was done:**
  - Added [`src/synthetic_generator.py`](./src/synthetic_generator.py) with a seeded `SyntheticConfig`, test/component generators, four-factor configuration values, and factorial iteration.
  - Added [`experiments/generate_synthetic_testbeds.py`](./experiments/generate_synthetic_testbeds.py) to generate suite CSV pairs, a manifest, summaries, and a report.
  - Added [`DEC-06`](./DECISIONS.md) defining synthetic setup ratios, sharing densities, fault-skew concentrations, suite sizes, and reproducibility conventions.
  - Added [`tests/test_synthetic_generator.py`](./tests/test_synthetic_generator.py) covering suite invariants, seed reproducibility, fault normalization, factorial size, parameter validation, and positive costs.
- **Observed output:**
  - Default seed 42 produced 81 suites: 3 suite sizes × 3 setup ratios × 3 sharing densities × 3 fault skews.
  - Generated [`data/synthetic/synthetic_manifest.csv`](./data/synthetic/synthetic_manifest.csv), [`synthetic_summary.json`](./data/synthetic/synthetic_summary.json), [`synthetic_testbed_report.md`](./data/synthetic/synthetic_testbed_report.md), and 162 suite-level CSV files.
  - Each test has positive execution time and at least one component; normalized fault potential sums to 1; every suite contains at least one binary fault.
- **Verification:** `python -m pytest tests/test_synthetic_generator.py tests/test_setup_mapping.py tests/test_analytical_proof.py -v` → 54 passed, 0 failed in `.venv`. `python experiments/generate_synthetic_testbeds.py` generated 81 suites successfully.
- **Next small loop:** `ALG-01` implement cost model, metrics, and tests.

---

## 2026-11-30 | `[L2-Data]` `DAT-03` — Setup-Component Mapping for Public Benchmarks
- **What was done:**
  - Added [`src/setup_mapping.py`](./src/setup_mapping.py) for deterministic Westermo and ABB mappings plus low/medium/high setup scaling.
  - Added [`experiments/build_setup_mappings.py`](./experiments/build_setup_mappings.py) to generate test-level mappings and [`data/processed/dat03_setup_component_mapping_report.md`](./data/processed/dat03_setup_component_mapping_report.md).
  - Added [`DEC-05`](./DECISIONS.md) documenting the augmentation, proxy limitations, runtime units, and regime definitions.
  - Added 7 focused unit tests in [`tests/test_setup_mapping.py`](./tests/test_setup_mapping.py).
- **Observed mapping coverage:**
  - Westermo: 354 actionable tests, 390 unique components, median 5 components/test.
  - Westermo component mapping: unique `wordNNNN` path tokens plus `rig:<system>` and `parameter:<parameters>`.
  - Paint Control: 89 tests mapped across 16 deterministic proxy clusters.
  - IOF/ROL: 1,941 tests mapped across 16 deterministic proxy clusters.
  - Low/medium/high component setup costs are 0.25x/1x/2x the benchmark median test runtime.
- **Limitations:**
  - Public source files contain no native component or setup-time fields.
  - Westermo anonymized metadata is used as a defensible configuration proxy.
  - ABB cluster assignment is explicitly synthetic and is not interpreted as inferred semantic robot subsystems.
- **Verification:** `python -m pytest tests/test_setup_mapping.py tests/test_analytical_proof.py -v` → 49 passed, 0 failed. The mapping generator completed and wrote Westermo, Paint Control, IOF/ROL test-level CSV files.
- **Next small loop:** `DAT-04` build the parameterized synthetic testbed generator.

---

## 2026-11-30 | `[L2-Data]` `DAT-02` - Download & Inspect ABB Robotics
- **What was done:**
  - Cloned `mregorova/RETECS` at commit `9980ab6035f7a961c56e3b33e202bf2c18d15e6f` and `AsmarMuqeet/BootQA` at commit `3569aebf5f0f240d49ef0e820fd9af8c2d27f26f3`.
  - Added [`experiments/inspect_abb_retecs.py`](./experiments/inspect_abb_retecs.py) to inspect cycle, duration, verdict, test-history, and suite-size structure.
  - Generated [`data/processed/abb_retecs_inspection_report.md`](./data/processed/abb_retecs_inspection_report.md).
- **Key findings:**
  - Paint Control: 25,594 rows, 89 unique test names, 25,594 unique execution IDs, 352 cycles, 4,956 failures (19.36%), median duration 25,736 dataset-native units, median suite size 76 tests, and 257 cycles with at least one failure.
  - IOF/ROL: 32,260 rows, 1,941 unique test names, 32,260 unique execution IDs, 320 cycles, 9,289 failures (28.79%), median duration 57,046 dataset-native units, median suite size 24 tests, and 271 cycles with at least one failure.
  - Both CSVs have no missing values or duplicate execution IDs.
  - BootQA's derived test `time` and `rate` CSVs match the RETECS unique-test median duration and observed failure-rate aggregates.
  - Neither dataset contains native component, rig, or setup-time fields; `Name` is only a numeric test identifier.
- **Verification:** `python experiments/inspect_abb_retecs.py` completed and wrote the report successfully.
- **Next small loop:** `DAT-03` design the transparent setup-component mapping for Westermo and ABB.

---

## 2026-11-30 | `[L2-Data]` `DAT-01` — Download & Inspect Westermo Test-Results-Dataset
- **What was done:**
  - Cloned `westermo/test-results-dataset` (CC BY 4.0) to `data/raw/westermo-test-results-dataset/`.
  - Extracted `test-results.csv` (128 MB, tab-separated) from `test-results.zip`.
  - Ran comprehensive Python inspection scripts covering schema, missing values, result distribution, test durations, session/cycle structure, path keyword analysis, and component-mapping potential.
  - Created full inspection report at [`data/processed/westermo_inspection_report.md`](./data/processed/westermo_inspection_report.md).
- **Key findings:**
  - **1,063,915 rows × 14 columns**, 361 unique test cases, 9 test systems, 528 days of nightly testing.
  - **Missing values:** Only `sduration` (0.82%); all test-level fields 100% complete.
  - **Result distribution:** 92.6% pass, 4.9% fail, 2.2% invalid, 0.3% unmappable. **Actionable failure rate: 5.03%** (nightly: 3.88%).
  - **Test durations:** Median 79s (mean 102s), range 1s–107,387s. P99 = 442s — outlier cap needed.
  - **Nightly sessions:** 5,649 sessions; median suite size 143 tests (P25=116, P75=169); 70.8% contain ≥1 failure.
  - **Path structure:** Space-separated anonymized keywords (`wordNNNN`), 2–7 words per path. **366 unique words** across 361 tests → natural mapping to setup components $A(T_i)$. 44 unique first-word groups act as protocol family clusters. Words shared by up to 39 tests provide rich component-reuse structure for the cost model.
  - **Parameters:** 20 unique values; 85% of tests use `p0-2`; limited discriminative power as sub-components.
  - **Component-mapping strategy for `DAT-03`:** `A(T_i) = {wordNNNN tokens in path(T_i)}`, `R(T_i) = oduration(T_i)`.
- **Verification:** Two Python inspection scripts (`inspect_westermo.py`, `inspect_westermo_2.py`) executed successfully against the full 1M+ row CSV. All reported numbers directly observed from pandas output.
- **Next small loop:** `DAT-02` (download & inspect ABB Robotics) or `DAT-03` (design setup-component mapping).

---

## 2026-11-30 | `[L2-Data]` `DEC-04` — Lock Dataset Selection: Westermo (Primary) + ABB (Secondary) + Synthetic
- **What was done:**
  - Evaluated 6 candidate TCP datasets (Westermo, ABB Paint Control/IOF/ROL, TCP-CI, SDC-Scissor, SIR/Defects4J) against 5 selection criteria: industrial/embedded origin, black-box observability, metadata for component mapping, TCP literature precedent, and public availability.
  - Recorded [`DEC-04`](./DECISIONS.md) adopting a 3-tier evaluation design:
    1. **Westermo** (primary) — richest metadata (`system`, `path`, `parameters`) for defensible component mapping.
    2. **ABB Paint Control & IOF/ROL** (secondary) — most cited TCP benchmark, enables direct comparison with 20+ prior papers; low marginal effort.
    3. **Synthetic generator** (`DAT-04`) — controlled sensitivity analysis across setup-to-execution ratio, sharing density, fault skew, and suite size.
  - Rejected TCP-CI (no hardware context), SDC-Scissor (simulation only), and SIR/Defects4J (violates black-box assumption).
  - Documented 5 explicit dataset selection criteria for Chapter 4, Section 4.2 (viva defense ready).
- **Key rationale:** Two real industrial benchmarks from distinct domains (networking + robotics) pre-empt generalizability concerns. More datasets multiply effort without adding hardware-dependent diversity. Fewer datasets invite examiner pushback.
- **Verification:** Decision documentation only; no code or data files modified.
- **Next small loop:** `DAT-01` (download & inspect Westermo) or `ISS-03`–`ISS-05` from L1-Model backlog.

---

## 2026-11-30 | `[L1-Model]` `ISS-01` — Verify & Finalize Section 4.3 Analytical Proof
- **What was done:**
  - Computationally verified every numerical claim in [`docs/analytical_proof_sec4_3.md`](./docs/analytical_proof_sec4_3.md) via exhaustive Python enumeration of all $5! = 120$ permutations (scratch script `verify_proof.py`).
  - All step costs, cumulative times, cumulative faults, makespans, $\text{APFD}_c$ values, and Faults@Budget numbers match the document exactly.
  - Expanded [`tests/test_analytical_proof.py`](./tests/test_analytical_proof.py) from the original 2 tests to **42 pytest assertions** organized in 9 test classes, covering:
    - Suite definition properties (fault sum = 1.0, standalone costs, total execution)
    - Each approach's step costs, makespans, cumulative faults, $\text{APFD}_c$, and Faults@Budget
    - Strict dominance of Approach 3 over Approaches 1 and 2 on all three metrics
    - Exhaustive 120-permutation: global min makespan = 65, Pareto-optimality, best $\text{APFD}_c$ among min-makespan sequences
    - Cost model edge cases (single test, identical/disjoint/superset/subset component transitions)
  - **42 passed, 0 failed** (`pytest tests/test_analytical_proof.py -v`, 0.13s).
  - Updated Section 4 of `analytical_proof_sec4_3.md` with the full **Pareto front table** (3 Pareto-optimal sequences) and enriched takeaways:
    - Approach 3 is the global minimum makespan (65 min) **and** achieves the best $\text{APFD}_c$ among all 24 sequences that tie at 65 min.
    - The highest-$\text{APFD}_c$ sequence overall (`0.6287`, `T1→T2→T4→T3→T5`) inflates makespan from 65 to 93 min (+43%), demonstrating the genuine trade-off that motivates bi-objective NSGA-II.
  - Added Section 5 (Computational Verification) to the document referencing the 42 pytest tests.
- **Key findings:**
  - Approach 3 (`T1→T2→T3→T4→T5`) strictly dominates Approach 2 (Fault-Only) on **all** evaluation criteria: makespan (65 vs 93, −30.1%), $\text{APFD}_c$ (0.5795 vs 0.5457, +6.2%), Faults@30min (0.58 vs 0.26, +2.23×).
  - The C1 cluster saves 28 min of setup transitions; the T4→T5 C2 reuse saves another 14 min.
  - **ISS-01 is fully resolved.** The original problem (Approach 2 beating Approach 3) no longer exists; the redesigned proof has been verified exhaustively and by pytest.
- **Verification:** `pytest tests/test_analytical_proof.py -v` → 42 passed, 0 failed.
- **Next small loop:** `DAT-01` (download & inspect Westermo `test-results-dataset`) or `ISS-03` / `ISS-04` / `ISS-05` from L1-Model backlog.

---

## 2026-11-29 | `[L1-Model]` `ISS-02` — Lock Eq. (4.2) Physical Bench-State & Teardown Assumption (A1)
- **What was done:**
  - Evaluated four candidate interpretations of Eq. (4.2) against RQ1–RQ3, implementation complexity, and public-benchmark grounding (`Westermo`, `ABB Robotics`): Exclusive Active-Rig with Folded Teardown (`A1`), Exclusive Active-Rig with Explicit Teardown `D(c)` (`A2`), Hybrid Mutex Slots + Persistent Cache (`B`), and Pure Persistent Cache (`C`).
  - Selected **A1 (Exclusive Active-Rig Isolation with Folded Teardown)** and recorded [`DEC-03`](./DECISIONS.md) in [`DECISIONS.md`](./DECISIONS.md).
  - Updated [`AGENTS.md`](./AGENTS.md) canonical conventions (`Section 6`) and marked `ISS-02` done in [`TASKBOARD.md`](./TASKBOARD.md).
  - Created [`docs/cost_model_assumptions.md`](./docs/cost_model_assumptions.md) with thesis/viva-ready worked numerical examples comparing **A1 vs. A2** (`S=10, R=5, D=2` trace) and demonstrating **Cost-Aware vs. Cost-Unaware** savings on **retests and immediate setup reuse**.
- **Key modeling rationale:**
  - Persistent bench cache (`C`) makes full-suite makespan order-invariant, contradicting RO2.
  - Explicit separate teardown (`A2`) pairs every setup with one teardown across a clean start/end run, making total makespan and optimal ordering equivalent to `A1` (`S'(c) = S(c) + D(c)`) while forcing an unmeasured second synthetic parameter `D(c)` on public datasets.
  - Under `A1`, consecutive reuse and immediate retests incur zero reconfiguration cost (`A(T_i) \ A(T_{i-1}) = empty`), charging only `R(T_i) = E(T_i) + rho(T_i)`.
- **Verification:** Documentation-only modeling loop; no Python source or test files modified.
- **Next small loop:** `ISS-01` (redesign Section 4.3 5-test analytical proof) or `DAT-01` (download and inspect Westermo `test-results-dataset`).

---

## 2026-11-28 | `[Setup]` `SET-01` — Python Environment & Test Runner Configuration
- **What was done:**
  - Installed standard Python `3.12.10` (`Python.Python.3.12` via `winget`, located at `C:\Users\tanse\AppData\Local\Programs\Python\Python312\python.exe`) because the pre-existing Microsoft Store `WindowsApps` Python alias failed inside the restricted execution environment.
  - Created `.venv` with Python `3.12.10` (`pip 25.0.1`) and added [`pyproject.toml`](./pyproject.toml), [`requirements.txt`](./requirements.txt), and [`tests/test_env_smoke.py`](./tests/test_env_smoke.py).
  - Updated [`README.md`](./README.md) with `.venv` setup and test execution commands.
- **Key findings / issues resolved:**
  - Windows Smart App Control (`VerifiedAndReputablePolicyState = 1`) blocked unsigned C-extension `.pyd` files from bleeding-edge PyPI releases (`pandas 3.1.1`, `matplotlib 3.11.2`, `scipy 1.18.1`, `cffi 2.1.1`).
  - Pinning established releases (`numpy==2.2.6`, `pandas==2.2.3`, `pyyaml==6.0.4`, `pymoo==0.6.2`, `cffi==1.17.1`, `scipy==1.15.2`, `matplotlib==3.9.4`, `pytest==9.2.0`) resolved all DLL load blocks cleanly.
- **Verification:**
  - `.\.venv\Scripts\python.exe -m pytest` ran inside the sandbox and passed (`3 passed, 13 warnings in 1.92s` in [`tests/test_env_smoke.py`](./tests/test_env_smoke.py), verifying `NSGA2`, `scipy.stats.mannwhitneyu`, `pandas`, `matplotlib`, `yaml`, and `src` package imports).
- **Next small loop:** `ISS-02` (clarify Eq. 4.2 physical setup/teardown assumption and log in `DECISIONS.md`).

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
