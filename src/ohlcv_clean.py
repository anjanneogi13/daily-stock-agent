"""Drop incomplete OHLCV bars before anything reads the "latest" bar.

Yahoo intermittently returns a placeholder bar for the current session
(typically during premarket) whose price fields are NaN. Every consumer that
reads ``df["close"].iloc[-1]`` then propagates NaN. On 2026-12-16 and
2026-12-23 this made 518/519 tickers fail scoring with
``ValueError: cannot convert float NaN to integer``, logged SPY as ``$nan``,
and pushed the regime/market guards into BEAR/defensive mode, producing
official no-pick days from bad data rather than real market conditions.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

_PRICE_COLUMNS = ("open", "high", "low", "close")


def drop_incomplete_bars(df: pd.DataFrame | None) -> pd.DataFrame:
    """Return ``df`` without rows whose open/high/low/close are missing.

    Column matching is case-insensitive so it works on raw yfinance frames
    (``Close``) and normalized frames (``close``). Frames without recognizable
    price columns are returned unchanged.
    """
    if df is None:
        return pd.DataFrame()
    if not isinstance(df, pd.DataFrame) or df.empty:
        return df
    cols = [c for c in df.columns if isinstance(c, str) and c.lower() in _PRICE_COLUMNS]
    if not cols:
        return df
    prices = df[cols].apply(pd.to_numeric, errors="coerce")
    complete = np.isfinite(prices.to_numpy(dtype=float)).all(axis=1)
    if complete.all():
        return df
    return df.loc[complete]
