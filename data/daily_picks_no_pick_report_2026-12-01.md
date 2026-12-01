# Daily Picks No-Pick Report

Monitoring-only failure evidence. No official picks were generated.

- Date: **2026-12-01**
- Reason: **No official picks generated after scoring/filtering/gating. This is not safe to treat as a successful daily-picks run; check data-provider/rate-limit/no-candidate logs and use watch-only fallback if needed.**
- Primary no-pick cause: **NO_PICK_UNKNOWN_POST_FILTER_GATING**
- Summary: **No official picks were generated after scoring/filtering/gating; inspect candidate diagnostics.**
- Paper trading enabled: **false**
- Live trading enabled: **false**
- Official premarket pick: **false**

## Pipeline
- capped_count: **15**
- data_readiness_passed: **True**
- data_readiness_status: **ready**
- fetched_count: **519**
- filtered_count: **15**
- final_pick_count: **0**
- hard_blocked_count: **4**
- post_hard_block_pick_count: **1**
- pre_hard_block_pick_count: **5**
- scored_count: **42**
- scorer_workers: **4**
- universe_count: **519**

## Market Data Health
- yfinance: attempts=**3254**, successes=**3253**, errors=**1**, rate_limited=**0**, unauthorized=**0**

## Hard-Blocked Finalists
- SNDK: **penny_stock** — missing entry price (broken upstream pick)
- MRSH: **sl_too_tight** — SL too tight (1.3% < 1.5% for $215 stock)
- KHC: **sl_too_tight** — SL too tight (1.8% < 2.5% for $25 stock)
- OMC: **sl_too_tight** — SL too tight (1.6% < 2.0% for $90 stock)
