"""T50: Nightly conductor — orchestrator + step isolation tests."""
import json
import pytest
from pathlib import Path

from src import nightly_conductor as nc
from src import learning_journal as lj


def test_step_wraps_success():
    summary = {"steps": {}}
    nc._step("ok_step", lambda: {"value": 42}, summary)
    assert summary["steps"]["ok_step"]["ok"] is True
    assert summary["steps"]["ok_step"]["result"] == {"value": 42}


def test_step_isolates_exception():
    summary = {"steps": {}}
    def boom(): raise ValueError("synthetic")
    nc._step("bad_step", boom, summary)
    assert summary["steps"]["bad_step"]["ok"] is False
    assert "ValueError" in summary["steps"]["bad_step"]["error"]


def test_step_handles_none_return():
    summary = {"steps": {}}
    nc._step("noop", lambda: None, summary)
    assert summary["steps"]["noop"]["ok"] is True
    assert summary["steps"]["noop"]["result"] == {}


def test_format_summary_text_basic():
    summary = {
        "ts": "2026-05-03T23:00:00",
        "ok_count": 2, "fail_count": 1,
        "steps": {
            "a": {"ok": True,  "result": {"x": 1}},
            "b": {"ok": True,  "result": {}},
            "c": {"ok": False, "error": "BoomError: oops"},
        },
    }
    text = nc.format_summary_text(summary)
    assert "Nightly Brain Run" in text
    assert "✅ 2 ok" in text
    assert "❌ 1 failed" in text
    assert "BoomError" in text


def test_load_universe_for_scan_empty(monkeypatch, tmp_path):
    monkeypatch.setattr(nc, "WATCHLIST_PATH", tmp_path / "wl.json")
    monkeypatch.setattr(nc, "PICKS_LOG", tmp_path / "p.csv")
    assert nc._load_universe_for_scan() == []


def test_load_universe_for_scan_picks_only(monkeypatch, tmp_path):
    p = tmp_path / "p.csv"
    p.write_text("ticker,pick_date\nAAPL,2026-05-01\nNVDA,2026-05-02\n")
    monkeypatch.setattr(nc, "WATCHLIST_PATH", tmp_path / "missing.json")
    monkeypatch.setattr(nc, "PICKS_LOG", p)
    res = nc._load_universe_for_scan()
    assert "AAPL" in res
    assert "NVDA" in res


def test_run_nightly_executes_all_steps_with_isolation(monkeypatch, tmp_path):
    """Even if every real step fails, conductor must produce a summary."""
    monkeypatch.setattr(lj, "JOURNAL", tmp_path / "learning_journal.jsonl")
    # Keep heartbeat writes out of the real repo's data/brain_state_meta.json
    monkeypatch.setattr(nc, "BRAIN_STATE_META_PATH", tmp_path / "brain_state_meta.json")
    # Force each step to raise — verify isolation
    monkeypatch.setattr(nc, "_step_pattern_scan",        lambda *a,**k: (_ for _ in ()).throw(RuntimeError("x")))
    monkeypatch.setattr(nc, "_step_pattern_stats",       lambda: (_ for _ in ()).throw(RuntimeError("x")))
    monkeypatch.setattr(nc, "_step_pattern_auto_enable_disable", lambda: (_ for _ in ()).throw(RuntimeError("x")))
    monkeypatch.setattr(nc, "_step_calibration_propose", lambda: (_ for _ in ()).throw(RuntimeError("x")))
    monkeypatch.setattr(nc, "_step_weight_apply",        lambda: (_ for _ in ()).throw(RuntimeError("x")))
    monkeypatch.setattr(nc, "_step_auto_promote",        lambda: (_ for _ in ()).throw(RuntimeError("x")))
    monkeypatch.setattr(nc, "_step_lesson_gc",           lambda: (_ for _ in ()).throw(RuntimeError("x")))
    monkeypatch.setattr(nc, "_step_agent_memoir",        lambda: (_ for _ in ()).throw(RuntimeError("x")))
    summary = nc.run_nightly()
    assert summary["fail_count"] == 8
    assert summary["ok_count"] == 0
    # All 8 steps appear in summary (added agent_memoir 2026-05-04)
    assert len(summary["steps"]) == 8


def test_calibration_propose_runs_on_raw_csv_picks_log(tmp_path, monkeypatch):
    """Nightly brain crashed every night with "'str' object has no attribute
    'get'": the factor-report dict was passed to propose() instead of the
    pick rows, and overall_summary() averaged raw CSV strings."""
    import csv
    from src import weight_proposer as wp

    log = tmp_path / "picks_log.csv"
    fields = ["pick_date", "ticker", "score", "rsi", "r_multiple", "status", "watch_only"]
    with log.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for i in range(80):
            w.writerow({"pick_date": "2026-12-01", "ticker": f"T{i}", "score": "0.9" if i < 40 else "0.6",
                        "rsi": "55", "r_multiple": "1.5" if i < 40 else "-1.0", "status": "tp_hit",
                        "watch_only": ""})
        w.writerow({"pick_date": "2026-12-01", "ticker": "WATCH", "score": "0.9", "rsi": "55",
                    "r_multiple": "9.0", "status": "tp_hit", "watch_only": "true"})
    monkeypatch.setattr(nc, "PICKS_LOG", log)
    monkeypatch.setattr(wp, "PROPOSALS", tmp_path / "weight_proposals.jsonl")

    result = nc._step_calibration_propose()

    assert result["proposals_written"] >= 1
    proposals = [json.loads(l) for l in (tmp_path / "weight_proposals.jsonl").read_text().splitlines()]
    assert {p["n"] for p in proposals} == {40}  # watch-only row would make one bucket 41
