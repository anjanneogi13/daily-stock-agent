#!/usr/bin/env python3
"""Report today's official Lane 1 decision state for workflow guards.

Before this helper, the daily-picks guard, the watchdog, and the late
watch-only fallback only looked at ``data/picks_log.csv``. A valid official
no-pick decision was therefore treated as "nothing happened": the agent re-ran
every 15 minutes (re-sending the no-pick Telegram each time), the watchdog
fired a false "picks missing" alert plus a rescue dispatch, and the first
post-cutoff run overwrote the real cause with ``NO_PICK_WINDOW_MISSED``.

States (printed as ``state=<state>`` and ``cause=<cause>`` lines so the
output can be appended to ``$GITHUB_OUTPUT`` directly):

- ``picks``              official (non watch-only) picks are logged
- ``no_pick_decided``    valid in-window official no-pick for a quality/safety
                         reason; final, first decision wins
- ``no_pick_retryable``  valid official no-pick caused by a data/runtime
                         failure; the agent may retry before the cutoff
- ``window_missed``      valid ``NO_PICK_WINDOW_MISSED`` guard artifact
- ``none``               no valid official decision yet

Read-only: no provider calls, no Telegram, no trading.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.validate_daily_no_pick import (  # noqa: E402
    default_et_date,
    load_no_pick_report,
    validate_no_pick_report,
)
from scripts.write_guard_no_pick_artifact import official_picks_logged_for_date  # noqa: E402

# No-pick causes that reflect broken inputs rather than a market judgement.
# A later in-window run may legitimately produce a different decision.
RETRYABLE_NO_PICK_CAUSES = frozenset({
    "NO_PICK_DATA_PROVIDER_DEGRADED",
    "NO_PICK_DATA_READINESS_FAILED",
    "NO_PICK_NO_SCORED_CANDIDATES",
    "NO_PICK_RUNTIME_FAILURE",
    "NO_PICK_OFFICIAL_PICK_ARTIFACT_VALIDATION_FAILED",
})


def official_decision_state(
    date_str: str,
    data_dir: Path = Path("data"),
    picks_log_path: Path | None = None,
) -> tuple[str, str]:
    picks_log_path = picks_log_path or data_dir / "picks_log.csv"
    if official_picks_logged_for_date(date_str, picks_log_path=picks_log_path) > 0:
        return "picks", ""

    payload, _ = load_no_pick_report(date_str, data_dir=data_dir)
    if not payload or payload.get("date") != date_str or validate_no_pick_report(payload):
        return "none", ""

    cause = str(payload.get("primary_no_pick_cause") or "")
    if cause == "NO_PICK_WINDOW_MISSED":
        return "window_missed", cause
    if cause in RETRYABLE_NO_PICK_CAUSES:
        return "no_pick_retryable", cause
    return "no_pick_decided", cause


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", default=default_et_date(), help="ET date, YYYY-MM-DD")
    parser.add_argument("--data-dir", default="data")
    args = parser.parse_args(argv)

    state, cause = official_decision_state(args.date, data_dir=Path(args.data_dir))
    print(f"state={state}")
    print(f"cause={cause}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
