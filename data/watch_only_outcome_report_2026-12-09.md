# Watch-Only Outcome Report

Monitoring-only evidence. Not official picks. Not buy instructions. Not paper trading.

- Date: **2026-12-09**
- Outcomes: **3**
- Evaluated: **3**
- Average end-of-window return: **-0.5716**
- Official pick stats mutated: **false**
- Paper trading enabled: **false**
- Live trading enabled: **false**

## Status Counts
- sl_hit: **1**
- timeout: **2**

## Outcomes
- AMD (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**0.3629**, mae=**-2.6928**, end_return=**-1.3406**, data=**bar_sequence_available**
  - OR quality=**failed_retest_or_range_reentry**, quality_score=**40**, sustained=**true**, false_breakout=**true**, volume=**weak**, time=**late_morning**, flags=**watch_only_opening_range_quality, retested_or_high_or_failed_inside_range, end_of_window_above_opening_range_high, volume_weak**
- DE (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**0.6829**, mae=**-1.0198**, end_return=**0.5345**, data=**bar_sequence_available**
  - OR quality=**failed_retest_or_range_reentry**, quality_score=**50**, sustained=**true**, false_breakout=**true**, volume=**confirmed**, time=**midday**, flags=**watch_only_opening_range_quality, retested_or_high_or_failed_inside_range, end_of_window_above_opening_range_high, volume_confirmed**
- NVO (opening_range_watch_only): status=**sl_hit**, tp_hit=**false**, sl_hit=**true**, which_hit_first=**sl**, mfe=**0.5191**, mae=**-0.9691**, end_return=**-0.9086**, data=**bar_sequence_available**
  - OR quality=**false_breakout_stop_hit**, quality_score=**5**, sustained=**false**, false_breakout=**true**, volume=**neutral**, time=**midday**, flags=**watch_only_opening_range_quality, retested_or_high_or_failed_inside_range, stop_hit_before_target**

## Safety

- This artifact is watch-only evidence.
- It must not be mixed with official pick performance.
- It did not write `data/picks_log.csv`.
- It did not write `data/signal_journal.jsonl`.
- It did not write `data/learning_journal.jsonl`.
- It did not create paper trades.
- It did not enable live trading.

