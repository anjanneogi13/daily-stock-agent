# Watch-Only Outcome Report

Monitoring-only evidence. Not official picks. Not buy instructions. Not paper trading.

- Date: **2026-12-24**
- Outcomes: **5**
- Evaluated: **2**
- Average end-of-window return: **-0.535**
- Official pick stats mutated: **false**
- Paper trading enabled: **false**
- Live trading enabled: **false**

## Status Counts
- missing_bar_data: **3**
- timeout: **2**

## Outcomes
- NVDA (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**0.6086**, mae=**-1.1282**, end_return=**-0.6097**, data=**bar_sequence_available**
  - OR quality=**failed_retest_or_range_reentry**, quality_score=**25**, sustained=**false**, false_breakout=**true**, volume=**neutral**, time=**opening_30m**, flags=**watch_only_opening_range_quality, retested_or_high_or_failed_inside_range**
- DE (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**0.0132**, mae=**-0.6132**, end_return=**-0.4603**, data=**bar_sequence_available**
  - OR quality=**sustained_breakout_no_target_yet**, quality_score=**65**, sustained=**true**, false_breakout=**false**, volume=**confirmed**, time=**midday**, flags=**watch_only_opening_range_quality, overextended_at_observation, end_of_window_above_opening_range_high, volume_confirmed**
- SNOW (opening_range_watch_only): status=**missing_bar_data**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**unknown**, mfe=**n/a**, mae=**n/a**, end_return=**n/a**, data=**bar_sequence_available_no_forward_bars_after_observation**
  - OR quality=**data_insufficient_no_forward_bars**, quality_score=**n/a**, sustained=**n/a**, false_breakout=**n/a**, volume=**not_evaluable_no_forward_bars**, time=**midday**, flags=**watch_only_opening_range_quality, no_forward_bars_after_observation**
- PFE (opening_range_watch_only): status=**missing_bar_data**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**unknown**, mfe=**n/a**, mae=**n/a**, end_return=**n/a**, data=**bar_sequence_available_no_forward_bars_after_observation**
  - OR quality=**data_insufficient_no_forward_bars**, quality_score=**n/a**, sustained=**n/a**, false_breakout=**n/a**, volume=**not_evaluable_no_forward_bars**, time=**midday**, flags=**watch_only_opening_range_quality, no_forward_bars_after_observation**
- AAPL (opening_range_watch_only): status=**missing_bar_data**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**unknown**, mfe=**n/a**, mae=**n/a**, end_return=**n/a**, data=**bar_sequence_available_no_forward_bars_after_observation**
  - OR quality=**data_insufficient_no_forward_bars**, quality_score=**n/a**, sustained=**n/a**, false_breakout=**n/a**, volume=**not_evaluable_no_forward_bars**, time=**midday**, flags=**watch_only_opening_range_quality, no_forward_bars_after_observation**

## Safety

- This artifact is watch-only evidence.
- It must not be mixed with official pick performance.
- It did not write `data/picks_log.csv`.
- It did not write `data/signal_journal.jsonl`.
- It did not write `data/learning_journal.jsonl`.
- It did not create paper trades.
- It did not enable live trading.

