# Watch-Only Outcome Report

Monitoring-only evidence. Not official picks. Not buy instructions. Not paper trading.

- Date: **2026-12-03**
- Outcomes: **3**
- Evaluated: **3**
- Average end-of-window return: **-0.4622**
- Official pick stats mutated: **false**
- Paper trading enabled: **false**
- Live trading enabled: **false**

## Status Counts
- timeout: **3**

## Outcomes
- QQQ (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**0.9565**, mae=**-0.127**, end_return=**0.2601**, data=**bar_sequence_available**
  - OR quality=**sustained_breakout_no_target_yet**, quality_score=**75**, sustained=**true**, false_breakout=**false**, volume=**confirmed**, time=**morning_followthrough**, flags=**watch_only_opening_range_quality, end_of_window_above_opening_range_high, volume_confirmed**
- TSLA (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**1.1026**, mae=**-0.6341**, end_return=**-0.4721**, data=**bar_sequence_available**
  - OR quality=**sustained_breakout_no_target_yet**, quality_score=**65**, sustained=**true**, false_breakout=**false**, volume=**weak**, time=**late_morning**, flags=**watch_only_opening_range_quality, end_of_window_above_opening_range_high, volume_weak**
- SBUX (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**0.0181**, mae=**-1.4548**, end_return=**-1.1747**, data=**bar_sequence_available**
  - OR quality=**failed_retest_or_range_reentry**, quality_score=**25**, sustained=**false**, false_breakout=**true**, volume=**neutral**, time=**midday**, flags=**watch_only_opening_range_quality, retested_or_high_or_failed_inside_range**

## Safety

- This artifact is watch-only evidence.
- It must not be mixed with official pick performance.
- It did not write `data/picks_log.csv`.
- It did not write `data/signal_journal.jsonl`.
- It did not write `data/learning_journal.jsonl`.
- It did not create paper trades.
- It did not enable live trading.

