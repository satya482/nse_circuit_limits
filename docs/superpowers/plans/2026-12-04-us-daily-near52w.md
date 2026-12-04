# US daily near-52-week scanner implementation plan

Warning: Educational information only. Consult a SEBI registered investment advisor.

Approved design: add a separate daily scanner and preserve the weekly scanner.
NYSE/NASDAQ common stocks, price > $5, market cap >= $300M without an upper
limit, average 10-day volume > 300K. Require 260 daily candles, close within
40% of the rolling 260-day HIGH and strictly above EMA200. Produce Markdown
and exchange-prefixed TradingView watchlists in five distance buckets.
An initially empty `us_new_listings.txt` bypasses universe and signal gates;
prices must still be valid and current. Deduplicate qualified manual symbols.

Execution is inline in the existing shared workspace; preserve unrelated edits.

1. Add failing selection, manual-list, pagination, preservation and integration
   tests in `tests/test_us_near_52w_high_scanner.py`; run focused pytest.
2. Add `us_daily_universe.py` for paginated membership and manual-list parsing.
   Expand `fetch_us_data.py` with this membership plus manual symbols, retaining
   the existing weekly and other US scanners' own eligibility rules.
3. Add `us_near_52w_high_scanner.py`, sharing the existing completed-US-session
   calendar helper and loading through `us_ohlc_db`. Validate SPY freshness,
   skip stale/invalid stocks, and preserve previous reports on total failure.
4. Add a PowerShell runner patterned on the existing weekly runner, publishing
   only latest and dated daily reports. Wire it after successful US_FetchData.
5. Run focused and weekly regression tests, PowerShell parser, a report dry run,
   and diff checks. Update HANDOFF.md with usage and verification evidence.

Use disclaimer.py constants for every generated Markdown report. No dashboard,
automatic IPO discovery, changes to weekly rules, or source publication requested.
