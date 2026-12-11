# DAT-06: Westermo N + rel=M Session Pipeline

- Scope: nightly (`sessiontype == 'N'`) main-branch (`rel == 'M') sessions.
- Valid target outcomes: `result in {0, 1}`. `result == 3` is retained
  only for `sys_profile`; `result == 2` is invalid and excluded.
- Deduplication key: `(tid, parameters)`, keeping the final valid run
  by `ostarted`/`oid`. This distinguishes parameter configurations while
  still removing valid retries.
- Temporal split: final 183 days of the source; ranking inputs are strictly
  earlier completed actionable outcomes on the same system.
- `cfg_signature` combines `wordNNNN` path tokens and a parameter prefix.
- Setup ratios 0.2x/1.0x/5.0x are normalized per suite: uniform
  component-switch cost is scaled so new-component setup equals the
  specified fraction of that suite's execution-time total.

## Coverage

- Eligible recent sessions: 40
- Session suites: 40
- Systems: 8