# DAT-01: Westermo Test-Results-Dataset Inspection Report

> **Task:** `DAT-01` `[L2-Data]` Download & inspect Westermo `test-results-dataset`
> **Date:** 2026-11-30
> **Source:** [westermo/test-results-dataset](https://github.com/westermo/test-results-dataset) (CC BY 4.0)
> **Local path:** `data/raw/westermo-test-results-dataset/`

---

## 1. Dataset Overview

| Property | Value |
|---|---|
| **Total rows** | 1,063,915 |
| **Columns** | 14 (`jid`, `system`, `sessiontype`, `rel`, `sstarted`, `sduration`, `fgstate`, `oid`, `tid`, `path`, `parameters`, `result`, `ostarted`, `oduration`) |
| **Unique test cases (`tid`)** | 361 |
| **Unique test paths** | 346 |
| **Unique sessions** (`jid` × `system`) | 15,530 |
| **Test systems** | 9 (system11–system96) |
| **Temporal span** | 528 days (1970-02-01 → 1971-08-02, anonymized) |
| **License** | CC BY 4.0 |

> Dates are anonymized (epoch starts Feb 1970). The data covers 500+ consecutive days of **nightly** system-level testing of Westermo's WeOS embedded networking products (industrial switches/routers).

---

## 2. Column Schema & Missing Values

| Column | Type | Missing | Description |
|---|---|---|---|
| `jid` | int64 | 0 | Job ID; (`jid`, `system`) = session key |
| `system` | str | 0 | Test system/rig name |
| `sessiontype` | str | 0 | `N` (nightly), `I` (issue-focused), `Q` (quarantine) |
| `rel` | str | 0 | Software release branch: `M` (main) or `B` (stable) |
| `sstarted` | str | 0 | Session start timestamp |
| `sduration` | float64 | **8,732 (0.82%)** | Session duration (seconds); NULL = abnormal termination |
| `fgstate` | str | 0 | Test framework git commit hash (truncated) |
| `oid` | int64 | 0 | Outcome ID (unique per test execution) |
| `tid` | int64 | 0 | Test case ID |
| `path` | str | 0 | Anonymized path (space-separated protocol keywords) |
| `parameters` | str | 0 | Parameter configuration string |
| `result` | int64 | 0 | Verdict: 0=pass, 1=fail, 2=invalid, 3=unmappable |
| `ostarted` | str | 0 | Test outcome start timestamp |
| `oduration` | int64 | 0 | Test execution duration (seconds) |

> `sduration` is the **only** column with missing values (0.82%), caused by abnormally terminated sessions. All test-level fields (`tid`, `path`, `parameters`, `result`, `oduration`) are 100% complete.

---

## 3. Result Distribution

| Code | Meaning | Count | % |
|---|---|---|---|
| 0 | **Pass** | 984,682 | 92.55% |
| 1 | **Fail** | 52,136 | 4.90% |
| 2 | **Invalid** (setup error) | 23,866 | 2.24% |
| 3 | **Unmappable** (missing HW) | 3,231 | 0.30% |

- **Actionable rows** (pass + fail): 1,036,818 (97.5%)
- **Failure rate** (among actionable): **5.03%**
- **Nightly failure rate**: **3.88%**

### Per-Test Failure Distribution (354 tests with pass/fail outcomes)

| Failure rate band | # Tests |
|---|---|
| Never failed (0%) | 20 |
| > 0% and ≤ 10% | 274 |
| > 10% and ≤ 50% | 54 |
| > 50% | 6 |
| Always failed (100%) | 4 |

> The 5% overall failure rate with 94% of tests failing at least once is **ideal for TCP evaluation** — enough failures to discriminate prioritization strategies, with realistic (not synthetic) failure distributions.

---

## 4. Test Duration Analysis (`oduration`)

| Statistic | Value (seconds) | Value (minutes) |
|---|---|---|
| Min | 1 | 0.02 |
| P25 | 43 | 0.72 |
| **Median** | **79** | **1.32** |
| Mean | 102 | 1.70 |
| P75 | 129 | 2.15 |
| P90 | 186 | 3.10 |
| P95 | 245 | 4.08 |
| P99 | 442 | 7.37 |
| Max | 107,387 | 1,790 |

- No zero-duration or negative-duration test executions.
- **Median test takes ~79 seconds** — typical for system-level embedded tests.
- Max outlier (107K seconds ≈ 30 hrs) likely represents a hung session; such outliers need filtering in experiments.

---

## 5. Session & Cycle Structure

### 5.1 Session Types

| Type | Rows | % |
|---|---|---|
| **N** (Nightly) | 1,001,918 | 94.2% |
| I (Issue-focused) | 38,300 | 3.6% |
| Q (Quarantine) | 23,697 | 2.2% |

### 5.2 Nightly Session Suite Sizes

| Percentile | Unique tests per session |
|---|---|
| P5 | 66 |
| P25 | 116 |
| **P50 (median)** | **143** |
| P75 | 169 |
| P95 | 196 |
| P100 (max) | 277 |

- **5,649 nightly sessions** across 9 systems
- **5,449 sessions** (96%) have ≥ 50 tests; **4,501** (80%) have ≥ 100 tests
- **70.8% of nightly sessions** contain at least 1 failure
- Median total test execution time per session: ~4.8 hours

### 5.3 System Breakdown (Nightly Only)

| System | Sessions | Median tests | Max tests | Median duration |
|---|---|---|---|---|
| system96 | 343 | 170 | 192 | 4.9 hrs |
| system30 | 879 | 167 | 277 | 5.0 hrs |
| system64 | 836 | 153 | 275 | 5.1 hrs |
| system46 | 849 | 151 | 273 | 5.0 hrs |
| system33 | 864 | 145 | 277 | 5.0 hrs |
| system11 | 114 | 140 | 157 | 8.3 hrs |
| system28 | 416 | 123 | 219 | 5.2 hrs |
| system21 | 440 | 119 | 140 | 4.4 hrs |
| system13 | 908 | 92 | 265 | 3.6 hrs |

> Suite sizes (100–200 tests per nightly session) are well-suited to our experimental design targets of $N \in \{50, 100, 200\}$.

---

## 6. Component-Mapping Potential (for `DAT-03`)

### 6.1 Path Structure

Paths are **space-separated anonymized keywords** (e.g., `word5904 word1638`), **not** directory-delimited. Each keyword represents a protocol, feature, or configuration concept (e.g., firewall, RSTP, VRRP, DHCP — all anonymized to `wordNNNN`).

| Path metric | Value |
|---|---|
| Words per path | 1–7 (median: 3) |
| Unique first words | 44 |
| Total unique words | 366 |
| Two-word prefix groups | 246 |

### 6.2 First-Word Groups (Protocol Families → Component Clusters)

The first word in each path acts as the **primary protocol/feature identifier**. The top first-word groups:

| First word | # Tests |
|---|---|
| word3774 | 39 |
| word4594 | 22 |
| word5854 | 21 |
| word8746 | 18 |
| word3386 | 17 |
| word7035 | 17 |
| word1638 | 16 |
| word9135 | 15 |
| word4942 | 14 |
| word1925 | 13 |

### 6.3 Word Sharing (Component Reuse Proxy)

Each word in a test path represents a protocol/feature that test requires. Words shared by many tests → **candidate setup components** for the cost model.

Top shared words:

| Word | Shared by N tests |
|---|---|
| word3774 | 39 |
| word1638 | 28 |
| word4594 | 28 |
| word5854 | 21 |
| word8746 | 20 |
| word3386 | 18 |
| word7035 | 17 |
| word7474 | 16 |
| word6848 | 16 |
| word9135 | 15 |

> **This is excellent for cost-aware TCP.** Path keywords naturally map to **setup components** $A(T_i)$ — each word represents a protocol/feature that must be configured on the test rig. Tests sharing words share components → setup reuse when sequenced consecutively. 366 unique words across 361 tests provide rich component-sharing structure.

### 6.4 Parameters Column

| Metric | Value |
|---|---|
| Non-null rows | 100% |
| Unique values | 20 |
| Dominant value | `p0-2` (306 of 361 tests, 85%) |

The `parameters` column encodes **topology/configuration variants** (e.g., `p0-2` likely means "2 devices in topology slot 0"). The 20 distinct values could serve as **sub-component** modifiers for setup cost, though the dominant `p0-2` limits its discriminative power.

### 6.5 Proposed Component-Mapping Strategy (for `DAT-03`)

```
A(Ti) = set of unique wordNNNN tokens in path(Ti)
       ∪ optional sub-component from parameters(Ti)
```

- **Primary components:** Each `wordNNNN` in the path → one setup component
- **Setup time S(c):** Assigned per-word using literature-grounded regimes (low/medium/high)
- **Component sharing:** Two consecutive tests share components = intersection of their word sets
- **System constraint:** `system` column identifies the **test rig** — could serve as a fixed-platform factor or rig-specific calibration

This directly feeds Eq. (4.1)–(4.3):
- $A(T_i) = \{\text{words in path}(T_i)\}$
- $A(T_i) \setminus A(T_{i-1}) =$ new setup components when transitioning from $T_{i-1}$ to $T_i$
- $R(T_i) = \text{oduration}(T_i)$ (direct from dataset)

---

## 7. Data Quality Summary

| Check | Status |
|---|---|
| All 14 expected columns present | ✅ |
| Missing values only in `sduration` (0.82%) | ✅ |
| No zero/negative test durations | ✅ |
| Result codes only {0,1,2,3} | ✅ |
| Failure rate realistic (5%) | ✅ |
| Sufficient test population (361 tests) | ✅ |
| Rich component metadata (366 words) | ✅ |
| Temporal continuity (528 days) | ✅ |
| Multiple test systems (9) | ✅ |

> **No data quality issues requiring repair.** The dataset is clean, complete (except trivially for `sduration`), and directly usable for cost-aware TCP experiments after the component-mapping step (`DAT-03`).

---

## 8. Recommended Experimental Usage

The original pooled-by-`tid` experiment table is retained as a legacy exploratory
baseline, not as a real nightly suite. The primary Westermo experiment follows
`DEC-10` in `experiments/run_westermo_rolling.py`:

1. Define a suite by one nightly `(jid, system)` session.
2. Keep each `oid` as a separate outcome instance, including repeated test IDs
   with different parameter values. Preserve all recorded verdict classes in
   the target suite; count only `result == 1` as a detected failing test.
3. Use only earlier completed, actionable nightly outcomes on the same rig and
   release to estimate failure risk, execution duration, and modeled setup
   baseline. Never use target-session or future outcomes as ranking inputs.
4. Rebuild components from the target outcome's own `path`, `system`, and
   `parameters`; these are metadata-derived proxies, not measured setup events.
5. Retain the original execution durations in evaluation and report the long
   tail as a limitation rather than silently capping observed target costs.
6. Interpret `result == 1` metrics as failing-test detection, not distinct-fault
   detection; no fault identities are present in the dataset.

---

## 9. File Inventory

| File | Size | Description |
|---|---|---|
| `data/test-results.zip` | 15 MB | Compressed test results |
| `data/test-results.csv` | 128 MB | Tab-separated, 1,063,915 rows × 14 cols |
| `data/fawlty/` | ~200 files | Daily test-framework code change logs |
| `data/weos/` | ~500 files | Daily WeOS main-branch code change logs |
| `data/weos-branches/a-f/` | ~300 files | Daily WeOS release-branch code change logs |
| `README.md` | — | Dataset documentation (Strandberg 2022) |

> The `fawlty/`, `weos/`, and `weos-branches/` directories contain **source code change keyword counts** — not test results. These could optionally inform code-churn–based fault prediction (future work), but are not needed for the core TCP cost model.
