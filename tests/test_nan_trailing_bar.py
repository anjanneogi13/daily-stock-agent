"""Regression: Yahoo premarket placeholder bars with NaN prices.

2026-12-16 / 2026-12-23 production runs: a trailing bar with Close=NaN made
518/519 tickers crash in scoring ("cannot convert float NaN to integer"),
logged SPY as $nan and forced the market guards into BEAR/defensive mode.
"""
import numpy as np
import pandas as pd

from src import data_fetcher, market_guard
from src.indicators import add_indicators, latest_signals
from src.risk_manager import atr_trade_plan, position_size


def _raw_history(rows=260, start=500.0, end=600.0):
    idx = pd.bdate_range(end="2026-12-23", periods=rows)
    close = np.linspace(start, end, rows)
    df = pd.DataFrame(
        {"Open": close, "High": close + 1, "Low": close - 1, "Close": close, "Volume": 1e7},
        index=idx,
    )
    # Premarket placeholder: open/high/low populated, Close missing.
    df.loc[pd.Timestamp("2026-12-24")] = [end, end + 1, end - 1, np.nan, 0.0]
    return df


class _FakeTicker:
    def __init__(self, *args, **kwargs):
        pass

    def history(self, *args, **kwargs):
        return _raw_history()


def test_fetch_ohlcv_drops_trailing_nan_bar(monkeypatch):
    monkeypatch.setattr(data_fetcher.yf, "Ticker", _FakeTicker)
    monkeypatch.setattr(data_fetcher, "record_market_data_event", lambda **kwargs: None)

    out = data_fetcher.fetch_ohlcv("SPY")

    assert len(out) == 260
    assert out["close"].iloc[-1] == 600.0
    sig = latest_signals(add_indicators(out))
    assert sig["close"] == 600.0


def test_spy_trend_ignores_trailing_nan_bar(monkeypatch):
    monkeypatch.setattr(market_guard.yf, "Ticker", _FakeTicker)

    trend = market_guard.spy_trend()

    assert trend == {"above_50dma": True, "above_200dma": True, "spy_close": 600.0}


def test_latest_signals_rejects_nan_close_instead_of_scoring_it():
    df = _raw_history().rename(columns=str.lower)

    assert latest_signals(add_indicators(df)) == {}


def test_position_sizing_never_raises_on_nan_price():
    assert position_size(10_000, 1.0, float("nan"), 95.0) == 0

    plan = atr_trade_plan(float("nan"), 2.0, 10_000)

    assert plan["quantity"] == 0
