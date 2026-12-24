"""Telegram daily sender should only mark dedup after confirmed delivery."""

from types import SimpleNamespace
from unittest.mock import Mock
import urllib.error


def test_send_dry_run_without_creds_is_success(monkeypatch, capsys):
    import scripts.send_layman_daily as sld

    monkeypatch.setattr(sld, "TOKEN", None)
    monkeypatch.setattr(sld, "CHATS", [])

    assert sld._send("hello") is True
    assert "dry-run" in capsys.readouterr().out


def test_send_returns_true_when_at_least_one_chat_succeeds(monkeypatch):
    import scripts.send_layman_daily as sld

    monkeypatch.setattr(sld, "TOKEN", "token")
    monkeypatch.setattr(sld, "CHATS", ["chat1", "chat2"])

    calls = []

    class Response:
        status = 200
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return False

    def fake_urlopen(url, data=None, timeout=20):
        calls.append(data)
        if len(calls) == 1:
            raise urllib.error.URLError("first chat markdown failed")
        return Response()

    monkeypatch.setattr(sld.urllib.request, "urlopen", fake_urlopen)

    assert sld._send("hello") is True
    assert len(calls) >= 2


def test_send_returns_false_when_all_chats_fail(monkeypatch):
    import scripts.send_layman_daily as sld

    monkeypatch.setattr(sld, "TOKEN", "token")
    monkeypatch.setattr(sld, "CHATS", ["chat1", "chat2"])
    monkeypatch.setattr(
        sld.urllib.request,
        "urlopen",
        Mock(side_effect=urllib.error.URLError("network down")),
    )

    assert sld._send("hello") is False


def test_main_does_not_mark_sent_when_delivery_fails(monkeypatch):
    import scripts.send_layman_daily as sld

    monkeypatch.setattr(sld, "_today_picks", lambda: [{"ticker": "AAPL"}])
    monkeypatch.setattr(sld, "_today_no_pick_report", lambda: {})
    monkeypatch.setattr(sld, "validate_official_user_output_state", lambda picks, no_pick_report=None: [])
    monkeypatch.setattr(sld, "build_message", lambda picks, no_pick_report=None: "message")
    monkeypatch.setattr(sld, "should_send", lambda msg: True)
    monkeypatch.setattr(sld, "_send", lambda msg: False)

    mark_sent = Mock()
    monkeypatch.setattr(sld, "mark_sent", mark_sent)

    assert sld.main() == 1
    mark_sent.assert_not_called()


def test_main_marks_sent_after_delivery_success(monkeypatch):
    import scripts.send_layman_daily as sld

    monkeypatch.setattr(sld, "_today_picks", lambda: [{"ticker": "AAPL"}])
    monkeypatch.setattr(sld, "_today_no_pick_report", lambda: {})
    monkeypatch.setattr(sld, "validate_official_user_output_state", lambda picks, no_pick_report=None: [])
    monkeypatch.setattr(sld, "build_message", lambda picks, no_pick_report=None: "message")
    monkeypatch.setattr(sld, "should_send", lambda msg: True)
    monkeypatch.setattr(sld, "_send", lambda msg: True)

    mark_sent = Mock()
    monkeypatch.setattr(sld, "mark_sent", mark_sent)

    assert sld.main() == 0
    mark_sent.assert_called_once_with("message")


def test_main_dedup_skip_does_not_send_or_mark(monkeypatch):
    import scripts.send_layman_daily as sld

    monkeypatch.setattr(sld, "_today_picks", lambda: [{"ticker": "AAPL"}])
    monkeypatch.setattr(sld, "_today_no_pick_report", lambda: {})
    monkeypatch.setattr(sld, "validate_official_user_output_state", lambda picks, no_pick_report=None: [])
    monkeypatch.setattr(sld, "build_message", lambda picks, no_pick_report=None: "message")
    monkeypatch.setattr(sld, "should_send", lambda msg: False)

    send = Mock()
    mark_sent = Mock()
    monkeypatch.setattr(sld, "_send", send)
    monkeypatch.setattr(sld, "mark_sent", mark_sent)

    assert sld.main() == 0
    send.assert_not_called()
    mark_sent.assert_not_called()

def test_build_message_marks_watch_only_without_actionable_buy():
    import scripts.send_layman_daily as sld

    msg = sld.build_message([{
        "ticker": "GILT",
        "trade_type": "swing",
        "score": "0.75",
        "entry": "18.34",
        "stop_loss": "17.50",
        "take_profit": "20.00",
        "qty": "10",
        "premarket_tag": "👀 WATCH ONLY",
        "premarket_reason": "could not verify fresh price — require fresh quote before entry",
        "premarket_actionable": False,
    }])

    assert "WATCH ONLY" in msg
    assert "No buy price is actionable" in msg
    assert "Require a fresh live quote" in msg
    assert "Buy at:" not in msg

def test_build_message_marks_generic_watch_only_without_actionable_buy():
    import scripts.send_layman_daily as sld

    msg = sld.build_message([{
        "ticker": "EXPD",
        "trade_type": "swing",
        "score": "0.75",
        "entry": "149.14",
        "stop_loss": "146.60",
        "take_profit": "153.37",
        "qty": "10",
        "watch_only": "True",
        "watch_only_reason": "news action window is intraday; not enough confirmation for a normal swing entry",
    }])

    assert "WATCH ONLY" in msg
    assert "news action window is intraday" in msg
    assert "Buy at:" not in msg


def test_official_no_pick_sent_once_per_date_and_cause_across_retry_runs(monkeypatch, tmp_path):
    """Each retry run embeds a new decision_id, so content-hash dedup never
    matched: 2026-12-23 sent the same no-pick message 4 times."""
    import scripts.send_layman_daily as sld
    from src import dedup_sender

    monkeypatch.setattr(dedup_sender, "DEDUP_PATH", tmp_path / "telegram_sent.json")
    monkeypatch.setenv("PICK_DATE", "2026-12-23")
    monkeypatch.delenv("FORCE_RESEND", raising=False)
    monkeypatch.setattr(sld, "_today_picks", lambda: [])
    monkeypatch.setattr(sld, "validate_official_user_output_state", lambda picks, no_pick_report=None: [])
    sent = []
    monkeypatch.setattr(sld, "_send", lambda msg: sent.append(msg) or True)

    for run_id, cause in (("111", "NO_PICK_NO_SCORED_CANDIDATES"),
                          ("222", "NO_PICK_NO_SCORED_CANDIDATES"),
                          ("333", "NO_PICK_FILTERS_REMOVED_ALL")):
        report = {"primary_no_pick_cause": cause, "decision_id": f"lane1:2026-12-23:NO_PICK:{cause}:{run_id}"}
        monkeypatch.setattr(sld, "_today_no_pick_report", lambda r=report: r)
        assert sld.main() == 0

    assert len(sent) == 2
    assert "NO_PICK_FILTERS_REMOVED_ALL" in sent[1]
