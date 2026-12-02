# Watch-Only Outcome Report

Monitoring-only evidence. Not official picks. Not buy instructions. Not paper trading.

- Date: **2026-12-02**
- Outcomes: **2**
- Evaluated: **2**
- Average end-of-window return: **-1.319**
- Official pick stats mutated: **false**
- Paper trading enabled: **false**
- Live trading enabled: **false**

## Status Counts
- sl_hit: **1**
- timeout: **1**

## Outcomes
- SBUX (opening_range_watch_only): status=**timeout**, tp_hit=**false**, sl_hit=**false**, which_hit_first=**neither**, mfe=**1.2189**, mae=**-0.3702**, end_return=**0.5327**, data=**bar_sequence_available**
  - OR quality=**sustained_breakout_no_target_yet**, quality_score=**65**, sustained=**true**, false_breakout=**false**, volume=**confirmed**, time=**opening_30m**, flags=**watch_only_opening_range_quality, overextended_at_observation, end_of_window_above_opening_range_high, volume_confirmed**
- ARM (opening_range_watch_only): status=**sl_hit**, tp_hit=**false**, sl_hit=**true**, which_hit_first=**sl**, mfe=**0.0503**, mae=**-3.2824**, end_return=**-3.1706**, data=**bar_sequence_available**
  - OR quality=**false_breakout_stop_hit**, quality_score=**5**, sustained=**false**, false_breakout=**true**, volume=**neutral**, time=**opening_30m**, flags=**watch_only_opening_range_quality, retested_or_high_or_failed_inside_range, stop_hit_before_target**

## Safety

- This artifact is watch-only evidence.
- It must not be mixed with official pick performance.
- It did not write `data/picks_log.csv`.
- It did not write `data/signal_journal.jsonl`.
- It did not write `data/learning_journal.jsonl`.
- It did not create paper trades.
- It did not enable live trading.

