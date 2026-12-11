"""Build DAT-06 Westermo session pipeline artifacts."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.westermo_pipeline import (  # noqa: E402
    build_session_suite,
    derive_sys_profile,
    load_westermo,
    select_recent_sessions,
)


SOURCE = ROOT / "data/raw/westermo-test-results-dataset/data/test-results.csv"
OUTPUT = ROOT / "data/processed/westermo_dat06"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=str(SOURCE))
    parser.add_argument("--output", default=str(OUTPUT))
    parser.add_argument("--window-days", type=int, default=183)
    parser.add_argument("--min-unique-tests", type=int, default=10)
    parser.add_argument("--sessions-per-system", type=int, default=5)
    args = parser.parse_args()

    frame = load_westermo(args.source)
    profile = derive_sys_profile(frame)
    manifest = select_recent_sessions(
        frame,
        evaluation_window_days=args.window_days,
        min_unique_tests=args.min_unique_tests,
        sessions_per_system=args.sessions_per_system,
    )

    suites: list[pd.DataFrame] = []
    for manifest_row in manifest.to_dict("records"):
        suite, _ = build_session_suite(frame, manifest_row)
        suite["session_id"] = (
            f"{manifest_row['system']}::{manifest_row['jid']}"
        )
        suites.append(suite)

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    manifest.to_csv(output / "session_manifest.csv", index=False)
    profile.to_csv(output / "sys_profile.csv", index=False)
    pd.concat(suites, ignore_index=True).to_csv(
        output / "session_suites.csv", index=False
    )

    lines = [
        "# DAT-06: Westermo N + rel=M Session Pipeline",
        "",
        "- Scope: nightly (`sessiontype == 'N'`) main-branch (`rel == 'M') sessions.",
        "- Valid target outcomes: `result in {0, 1}`. `result == 3` is retained",
        "  only for `sys_profile`; `result == 2` is invalid and excluded.",
        "- Deduplication key: `(tid, parameters)`, keeping the final valid run",
        "  by `ostarted`/`oid`. This distinguishes parameter configurations while",
        "  still removing valid retries.",
        "- Temporal split: final 183 days of the source; ranking inputs are strictly",
        "  earlier completed actionable outcomes on the same system.",
        "- `cfg_signature` combines `wordNNNN` path tokens and a parameter prefix.",
        "- Setup ratios 0.2x/1.0x/5.0x are normalized per suite: uniform",
        "  component-switch cost is scaled so new-component setup equals the",
        "  specified fraction of that suite's execution-time total.",
        "",
        "## Coverage",
        "",
        f"- Eligible recent sessions: {len(manifest)}",
        f"- Session suites: {len(suites)}",
        f"- Systems: {manifest['system'].nunique()}",
    ]
    (output / "dat06_pipeline_report.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )
    print(output)


if __name__ == "__main__":
    main()
