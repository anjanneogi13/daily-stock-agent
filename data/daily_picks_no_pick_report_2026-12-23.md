# Daily Picks No-Pick Report

Monitoring-only failure evidence. No official picks were generated.

- Date: **2026-12-23**
- Reason: **No official picks generated after scoring/filtering/gating. This is not safe to treat as a successful daily-picks run; check data-provider/rate-limit/no-candidate logs and use watch-only fallback if needed.**
- Primary no-pick cause: **NO_PICK_NO_SCORED_CANDIDATES**
- Summary: **No official picks were generated because no candidates survived scoring.**
- Paper trading enabled: **false**
- Live trading enabled: **false**
- Official premarket pick: **false**

## Pipeline
- capped_count: **0**
- data_readiness_passed: **True**
- data_readiness_status: **ready**
- fetched_count: **519**
- filtered_count: **0**
- final_pick_count: **0**
- hard_blocked_count: **0**
- post_hard_block_pick_count: **0**
- pre_hard_block_pick_count: **0**
- scored_count: **0**
- scorer_workers: **4**
- universe_count: **519**

## Market Data Health
- yfinance: attempts=**4172**, successes=**4169**, errors=**3**, rate_limited=**3**, unauthorized=**0**

## Secondary Causes
- YFINANCE_PROVIDER_DEGRADED
