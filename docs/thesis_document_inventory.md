# Thesis Document Inventory and Chapter Baseline

**Updated:** 2026-11-30

## Source Documents

### 1. Initial Dissertation Draft

**File:** [`thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`](../thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx)

**Role:** Primary working manuscript and the source for the research narrative, chapter structure, equations, analytical proof, literature, and proposed method.

**Evidence of structure:** 756 paragraphs, 21 tables, and a five-chapter outline.

**Status:** Draft-level manuscript, not yet an updated final dissertation. It contains earlier proprietary/hearing-aid and NLP-oriented assumptions that must be reconciled with the accepted public-benchmark scope.

**Use for the rewrite:**
- Retain useful wording and structure from Chapters 1-4.
- Replace proprietary data assumptions.
- Replace NLP-based document extraction.
- Revise the Chapter 4 experimental design and replace proposed/illustrative results with observed experiment results.
- Add a complete Chapter 5 after empirical work is completed.

### 2. Dissertation II Proposal Form

**File:** [`thesis/MECS Dissertation Proposal Form - Tan Seng Hooi.docx`](../thesis/MECS%20Dissertation%20Proposal%20Form%20-%20Tan%20Seng%20Hooi.docx)

**Role:** Short-form approved proposal statement defining the title, problem, aim, objectives, scope, and intended contribution.

**Use for the rewrite:**
- Use as the formal scope baseline and aid in chapter consistency.
- Preserve the approved title unless supervisor approval is obtained for a change.
- Treat the original "real-world hardware" and "minor firmware release rounds" validation wording as superseded where it conflicts with the public-benchmark and synthetic design.
- The proposal form's NLP software requirement is historical and must not be carried forward; [DEC-09](../DECISIONS.md) removes NLP from the implementation and thesis method.

### 3. UTM Thesis Reference Template

**File:** [`thesis/UTM-Thesis-Template-v5-2026-Reference.dotx`](../thesis/UTM-Thesis-Template-v5-2026-Reference.dotx)

**Role:** Formatting and chapter-reference template supplied by the supervisor.

**Use for the rewrite:**
- Build the final manuscript in the `.dotx`-derived Word format or an equivalent copy that preserves the UTM formatting conventions.
- Follow the template's five-chapter organization and front matter.
- Use the template's heading, table, figure, equation, caption, reference, and appendix conventions.
- Treat the template's example text, such as placeholder time-series results and pseudo-code, as formatting demonstrations only.

## Canonical Chapter Structure

| Chapter | Template purpose | Current position | Required work |
|---|---|---:|---|
| Chapter 1 | Introduction, background, problem, aim, RQ, objectives, scope | Partial draft | Generalize to hardware-dependent systems; align RQ/objectives with public benchmarks and DEC-01/DEC-04 |
| Chapter 2 | Literature review, state of the art, limitations, research gap | Partial draft | Complete the hardware setup/cost-aware TCP literature gap review and remove unsupported claims |
| Chapter 3 | Research methodology, framework, tools, data preparation, validation | Partial methodology | Document public-dataset pipeline, synthetic design, baselines, NSGA-II, metrics, seeds, and evaluation protocol; remove NLP and proprietary assumptions |
| Chapter 4 | Proposed work, analytical proofs, results, discussion | Analytical proof present; implementation incomplete | Add the implemented cost model and algorithm, observed benchmark/synthetic results, Pareto/front analysis, tables, plots, and statistical tests |
| Chapter 5 | Outcomes, contributions, future work | Placeholder-level | Write only after RQ3 experiments and validated findings exist |

## Chapter Readiness Baseline

**Overall manuscript progress toward a Chapter 1-4 submission: approximately 35-40%.**

- **Foundation and scope:** Strong.
- **Public data and synthetic evidence:** Ready for algorithm experiments.
- **Algorithm implementation:** Not yet complete.
- **Experimental results:** No multi-seed results are yet recorded.
- **Chapter 4 empirical section:** Blocked on L3-Algo.
- **Chapter 5:** Premature until observed results are available.

## Recommended Writing Sequence

1. Finish and test the cost model and metrics.
2. Implement the baseline prioritizers.
3. Implement cost-aware NSGA-II.
4. Run the common experimental protocol across all datasets and seeds.
5. Produce statistical tests and effect sizes.
6. Rewrite Chapters 1, 2, and 3 against the accepted DEC-01 to DEC-09 scope.
7. Populate Chapter 4.4 and all figures/tables from observed results.
8. Draft Chapter 5 from verified contributions and limitations.
