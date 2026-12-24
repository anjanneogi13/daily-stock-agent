"""Lane 1 official-decision state: a valid no-pick is a decision too.

2026-12-23 evidence: Daily Picks produced a valid official no-pick at 08:13 ET,
yet the guard re-ran the agent at 08:24/08:52/09:14 ET (each re-sending
Telegram), the watchdog alerted "picks missing", and the 09:26 ET run
overwrote the real cause with NO_PICK_WINDOW_MISSED.

These tests execute the real daily-picks guard step from the workflow YAML
with a fake clock.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from scripts.official_decision_state import official_decision_state
from scripts.write_guard_no_pick_artifact import write_guard_no_pick_artifact

REPO = Path(__file__).resolve().parent.parent
DATE = "2026-12-23"  # a regular NYSE trading day (Wednesday)


def _write_no_pick(data_dir: Path, cause: str) -> None:
    # Agent-produced causes share the guard artifact schema; only the cause differs.
    write_guard_no_pick_artifact(date_str=DATE, cause="NO_PICK_DUPLICATE_ALREADY_LOGGED", data_dir=data_dir)
    path = data_dir / f"daily_picks_no_pick_report_{DATE}.json"
    payload = json.loads(path.read_text())
    payload["primary_no_pick_cause"] = cause
    path.write_text(json.dumps(payload))


@pytest.mark.parametrize("cause, expected", [
    ("NO_PICK_FILTERS_REMOVED_ALL", "no_pick_decided"),
    ("NO_PICK_ALL_FINALISTS_HARD_BLOCKED", "no_pick_decided"),
    ("NO_PICK_NO_SCORED_CANDIDATES", "no_pick_retryable"),
    ("NO_PICK_RUNTIME_FAILURE", "no_pick_retryable"),
    ("NO_PICK_WINDOW_MISSED", "window_missed"),
])
def test_official_decision_state_classifies_no_pick_causes(tmp_path, cause, expected):
    _write_no_pick(tmp_path, cause)

    assert official_decision_state(DATE, data_dir=tmp_path) == (expected, cause)


def test_official_decision_state_none_without_valid_artifact(tmp_path):
    assert official_decision_state(DATE, data_dir=tmp_path) == ("none", "")
    (tmp_path / f"daily_picks_no_pick_report_{DATE}.json").write_text('{"date": "%s"}' % DATE)
    assert official_decision_state(DATE, data_dir=tmp_path) == ("none", "")


def _guard_script() -> str:
    wf = yaml.safe_load((REPO / ".github/workflows/daily-picks.yml").read_text())
    steps = wf["jobs"]["run-picks"]["steps"]
    return next(s["run"] for s in steps if s.get("id") == "guard")


def _run_guard(tmp_path: Path, hhmm: str) -> dict:
    for name in ("scripts", "src", "config", "config.yaml"):
        link = tmp_path / name
        if not link.exists():
            link.symlink_to(REPO / name)
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    fake_date = bindir / "date"
    hh, mm = hhmm.split(":")
    fake_date.write_text(
        "#!/bin/sh\n"
        f'case "$1" in +%H) echo {hh};; +%M) echo {mm};; +%Y-%m-%d) echo {DATE};; '
        '*) exec /bin/date "$@";; esac\n'
    )
    fake_date.chmod(0o755)
    out = tmp_path / "github_output"
    out.write_text("")
    env = {**os.environ, "PATH": f"{bindir}:{Path(sys.executable).parent}:{os.environ['PATH']}", "GITHUB_OUTPUT": str(out),
           "PYTHONPATH": str(tmp_path)}
    proc = subprocess.run(["bash", "-e", "-c", _guard_script()], cwd=tmp_path, env=env,
                          capture_output=True, text=True, timeout=120)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    outputs = dict(line.split("=", 1) for line in out.read_text().splitlines() if "=" in line)
    return outputs


def _cause_on_disk(tmp_path: Path) -> str:
    path = tmp_path / "data" / f"daily_picks_no_pick_report_{DATE}.json"
    return json.loads(path.read_text())["primary_no_pick_cause"]


def test_guard_skips_rerun_after_final_in_window_no_pick(tmp_path):
    _write_no_pick(tmp_path / "data", "NO_PICK_FILTERS_REMOVED_ALL")

    for hhmm in ("08:45", "09:30"):
        outputs = _run_guard(tmp_path, hhmm)
        assert outputs["should_run"] == "false"
        assert outputs["missed_window"] == "false"
        assert _cause_on_disk(tmp_path) == "NO_PICK_FILTERS_REMOVED_ALL"


def test_guard_retries_failure_no_pick_in_window_and_keeps_it_after_cutoff(tmp_path):
    _write_no_pick(tmp_path / "data", "NO_PICK_NO_SCORED_CANDIDATES")

    assert _run_guard(tmp_path, "08:45")["should_run"] == "true"

    outputs = _run_guard(tmp_path, "09:30")
    assert outputs["should_run"] == "false"
    assert outputs["missed_window"] == "true"
    assert _cause_on_disk(tmp_path) == "NO_PICK_NO_SCORED_CANDIDATES"


def test_guard_writes_window_missed_when_no_decision_exists(tmp_path):
    (tmp_path / "data").mkdir()

    outputs = _run_guard(tmp_path, "09:30")

    assert outputs["missed_window"] == "true"
    assert _cause_on_disk(tmp_path) == "NO_PICK_WINDOW_MISSED"
