> Warning: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.

# Repo Handoff

2027-01-01 — Chartink MBM 2.0 (magnitude)

- GitHub Actions runs chartink_abv10ma.py weekdays at 16:00 IST or manually.
  It reads dashboard 433568's public widget data behind the browser CSV,
  replaces overlapping dates and retains older dates in chartink/abv10ma.txt.
  Copy YYMM:DDpppp lines from chartink/abv10ma.md or the job summary (pppp is hundredths of a percent).
  Use --csv PATH for offline import. Live historical percentages can change.

Updated 2026-12-30 by Codex, circuit revision workflow repair:

- GitHub Actions now installs only requests, beautifulsoup4 and python-dateutil;
  the broad scanner requirements remain unchanged. Five focused unittest tests
  run before the generator. Invalid watchlist or NSE CSV fails closed;
  generated Markdown and HTML include the existing SEBI disclaimer.
- Python 3.10.22 isolated test fetched 191 watchlist symbols and 1,215 NSE
  revision rows; 22 matched the existing four circuit-change patterns.
  The workflow stages both generated reports, never raw nse.csv.


Updated 2026-12-25 by Codex, local breadth recovery:

- Inserted and verified 5,743 missing EQ candles for 1,167 symbols across
  December 4-24 using official unadjusted NSE daily files. Delivery volumes
  matched throughout. Eleven sampled candles matched NSE Bhavcopy MCP.
  Local insert record and source files are in logs/dec26_recovery/.
- Updated affected manifest entries and rebuilt 15 breadth sessions and
  dashboard/breadth.html. December 24 eligibility rose from 1,555 to 2,687.
  December 21-23 have no historical live WT composition. Separate raw estimates
  are in data/wt_composition_estimates_2026-12-21_to_23.csv. Recovery outputs
  published and verified on origin/main at 628cad71. SQLite remains local.

Updated 2026-12-25 by Codex, missed scheduled-job recovery:

- December 24 AllScanners completed 39/39; BreadthMonitor also completed.
  Disabled individual tasks are covered by the orchestrator, not missed jobs.
- Separate FNO_ZLEMA25, FetchDelivery and KGPipeline launch attempts failed
  before logs on December 24; their last existing logs were December 18.
- Reran F&O scanner against December 24 OHLC; live NSE universe endpoint
  returned 404, so the scanner used its existing 209-symbol cached fallback.
- Recovered December 21-24 delivery data: 11,271 rows, four dates completed,
  zero pending/failed. Rebuilt Institutional Footprint and December 24 delivery
  markers/dashboards; generated reports carry the SEBI registered disclaimer.
- KGPipeline rerun remains unsuccessful: Neo4j localhost:7687 refuses connections.
  Its runner ignores native Python failures and misleadingly exits zero/prints
  DONE; inspect logs/kg_pipeline_2026-12-25.log before claiming recovery.
  No scheduler settings changed. Unrelated pre-existing edits remain intact.

Updated 2026-12-18 by Codex, OCI webhook application planning:

- User created an OCI account and requested a complete next-session plan:
  `docs/superpowers/plans/2026-12-18-oci-dhan-webhook-implementation.md`.
- Proposed standalone service receives TradingView alerts and executes Dhan
  CNC/MTF orders on a Mumbai E4 VM, weekdays 08:00-18:00 IST. Plan only:
  no service code, cloud resources, schedules, credentials or orders created.
- Keep it separate from scanner workflows. Local dry-run development is the
  next step; billable provisioning, public deployment, pushing and live orders
  require the user's relevant authorization. Preserve existing unrelated edits.

Updated 2026-12-06 by Codex, monthly Darvas chart support:

- `pine_scripts/Monthly_Darvas_Box.pine` accepts standard 1D and 1W charts.
  Monthly calculations and candle modes are unchanged; projections span 15
  chart bars (daily on 1D, weekly on 1W). Static diff checks passed; TradingView
  compilation and visual behavior remain unverified.

Updated 2026-12-06 by Codex, monthly Darvas on daily:

- Added `pine_scripts/Monthly_Darvas_Box.pine`: monthly Darvas calculations,
  default length 5 months, completed/developing monthly candle modes, 1D guard,
  olive/purple levels and 15 trading-bar projections, matching the supplied script.
- Static adaptation checks passed; TradingView compilation and visual behavior
  remain unverified. Weekly script unchanged. User authorized git push.

Updated 2026-12-04 by Codex, US daily near-52-week scanner:

- `us_near_52w_high_scanner.py` adds a separate daily report: at least 260
  candles, close within 40% of rolling 260-day HIGH and strictly above EMA200.
  `us_daily_universe.py` paginates NYSE/NASDAQ common stocks with price > $5,
  market cap >= $300M without an upper limit, average 10-day volume > 300K.
- `fetch_us_data.py` fetches this expanded universe and `us_new_listings.txt`.
  The initially empty manual list accepts NASDAQ:SYMBOL / NYSE:SYMBOL or bare
  tickers with resolvable exchanges; entries bypass universe and signal gates.
  Yahoo share-class mapping preserves TradingView/DB names (BRK.B -> BRK-B).
  Single-ticker MultiIndex downloads now work. Weekly scanner rules stay intact.
- Output: `us_near_52w_high_daily_scans/us_near_52w_high_daily_latest.md` plus
  an IST generation-date archive. Includes five distance buckets, manual new
  listings, exchange-prefixed TradingView imports and data-quality counts.
  Uses latest completed NYSE session, excludes stale/invalid stock prices,
  and preserves previous reports on missing/stale SPY or total stock failure.
- `run_all_scanners.ps1` invokes `run_us_near_52w_high_scanner.ps1` after a
  successful US_FetchData, before the existing weekly scanner. Runner logs
  and publishes only its two reports using the existing production convention.
  For generation without publishing: `python us_near_52w_high_scanner.py`.
- Validation: 69 focused US tests passed; all PowerShell files parse correctly.
  Live universe verified: 2,219 stocks including large caps. User authorized
  commit and push on 2026-12-04; local caches and database stay local.
  Live initial fetch exited 0: 742 backfills and 1,478 delta updates. Daily
  report for US price date 2026-12-03: 827 qualified, 0 manual, 577 excluded
  for stale/missing/invalid prices, 85 short history, 730 outside signal.
  Report row uniqueness, exchange prefixes and disclaimer verified. Existing
  malformed historical stock candles are excluded; no source-data repair done.

Updated 2026-12-03 by Codex, scanner OHLC gap repair:

- `tools/repair_near52_ohlc.py --apply` audits the latest near-52W cohort plus
  benchmark over the 1Y chart window against actual Kite index sessions.
  Uses current exact instruments and verified -BE/-BZ/-SM/-ST aliases.
  Inserts missing candles only; keeps source-unavailable dates as real gaps.
- Suspected non-session rows require a day-specific benchmark request plus
  confirmation that NIFTY 50 also has no candle. A missing date in a range
  response alone cannot authorize deletion. Conflicting calendars abort.
  Undo snapshots and source exceptions stay in ignored `logs/`; local DB and
  credentials are never committed. Existing valid prices are preserved.
- Executed source-verified repair: 368 missing candles inserted, 1,247 false
  session rows removed from the 331-stock cohort plus benchmark. Remaining:
  GCSL 1 session and CCAVENUE 4 sessions have no Kite historical candle.
  Default 1M displayed stocks have zero missing price points after rebuild.
- The near-52W chart runner now repairs data before generating either chart
  page, within NSE_AllScanners. Kite source errors exit before publishing.
  `fetch_data.delta_update` confirms an actual historical benchmark session
  before assigning quotes to today's date, preventing holiday duplicate bars.
- NSE_AllScanners and NSE_BreadthMonitor were Ready during the repair; a full
  scanner rerun was not triggered. Refreshing the expired local Kite token
  used the existing auth script. Only the repaired comparison page was rebuilt.

Updated 2026-12-03 by Codex, near-52W benchmark comparison:

- `near_52w_benchmark_dashboard.py` reads the latest near-52W report and local
  OHLC through `ohlc_db`, writing `dashboard/near_52w_benchmark.html` atomically.
  TradingView Lightweight Charts (existing vendored v4.1.3) renders the lines;
  `templates/near_52w_benchmark.html` retains SVG only for spaced symbol labels.
  The existing `dashboard/vendor/lightweight-charts.js` is required; no CDN.
  Contiguous runs are separate series so missing dates remain visible gaps.
  Chart instances are disposed on redraw; crosshair, pan/zoom and pinning supported.
- Performance rebases stock and NIFTY MIDSML 400 closes to 100. Relative Strength
  rebases the stock/benchmark ratio to 100; its benchmark reference is flat 100.
  Shared calendar 1M/3M/6M/1Y windows (default 1M), industry panels by default
  with a 52W Distance grouping option, full
  member tables, sorting, search, selection and spaced endpoint labels.
- Industry labels reuse `.union_chart_cache/industries.json` without fetching
  or mutating the cache; missing labels go to Unclassified. Each industry has
  its own chart and table. Charts initialize near the viewport to limit canvas
  memory, with observers and charts disposed on regrouping.
- Display only stocks with strictly positive return difference versus the benchmark
  over the selected period, in both charts and tables. Ties and unavailable
  histories are hidden; bucket counts retain the full scanner-member total.
- All eligible stocks start selected. Common actual start/end closes required;
  internal missing sessions remain gaps. Unavailable IPOs stay in embedded data.
  Report age and price end date are explicit; latest cohort is not a backtest.
- `run_near_52w_high_chart_dashboard.ps1` now builds both chart pages and includes
  both outputs in its existing commit/push. Generator failure exits before publish.
  `NSE_AllScanners` invokes this runner after `Near52WHigh`; no additional task.
  Verified 2026-12-03: existing task enabled/Ready, weekdays 15:35 IST, invoking
  `run_all_scanners.ps1`. Local generation does not fetch data; the complete
  scanner orchestration was not manually triggered for this integration.
- Verification: focused Python tests plus `node tests/test_near_52w_benchmark_ui.cjs`
  exercise the embedded renderer and actual generated endpoint labels. Native
  Chrome inspection covered the default chart, RS, 1M and Clear/Select all.
  Browser DOM automation was unavailable; narrow chart sizing is checked in the
  DOM-adapter tests rather than a mobile browser emulator.

Updated 2026-11-26 by Codex, cluster developing weekly RS breadth:

- Each cluster row adds sortable RS > W EMA9 (above/evaluated), RS Breadth %
  and RS Unavailable. Evaluate all eligible members of that group, including
  those with falling ZL. Percentages exclude unavailable members; the page
  explains the denominator and separately reports the unavailable count.
- Weekly RS = stock weekly close / NIFTY MIDSML 400 weekly close * 1000.
  Current developing week included; require strict RS > EMA9(adjust=False),
  at least nine consecutive weekly closes with matching actual final sessions.
  Missing/stale/invalid/short histories are unavailable, not below EMA9.
- Weekly history is loaded separately (1,500 bars). The existing 60-bar ZL
  calculation and all seven original fields in all 29 rows were verified
  unchanged. This adds annotations, not a scan gate. Extended report parser
  retains compatibility with legacy seven-column data (RS shown unavailable).
- Generation uses the existing SectorRotation runner in NSE_AllScanners.

Updated 2026-11-26 by Codex, cluster sorting and expanded members:

- Every cluster table header toggles ascending/descending sorting; counts,
  percentages and days sort numerically, missing values stay last. Header
  buttons support keyboard activation and expose aria-sort state.
- Sector reports now retain every rising member rather than a six-symbol
  preview; cluster.html displays all of them. All 29 rows' member counts match
  their ZL Rising numerator. Ten focused Python/Node tests passed; review found
  no concrete bugs. Existing scheduled generation retains these changes.

Updated 2026-11-26 by Codex, cluster universe and membership maintenance:

- Approved cluster universe: all NSE common equities including IPOs, price
  strictly > Rs25, market cap Rs1,000 crore to Rs5 lakh crore inclusive.
  `tools/company_fetcher.py` paginates discovery without a stock-count cap;
  empty/incomplete/invalid responses preserve the previous snapshot.
- `run_cluster_discovery.ps1` now runs before FetchData in NSE_AllScanners.
  Shared OHLC collection includes all discovered cluster symbols, including
  those above the old Rs1 lakh crore ceiling and new same-day instruments.
- `cluster_membership.py` performs due weekly membership updates and monthly
  existing-description refreshes before SectorRotation. Successful ISO weeks
  and calendar months are recorded in `data/cluster_membership_state.json`.
  First successful run of a new period catches up after a missed schedule.
  Failed existing-description refreshes retain good cache and remain due;
  successful per-symbol timestamps avoid repeating completed work on retry.
- Peer building uses only eligible descriptions, retains group identities by
  overlap and applies manual overrides. Daily sector scans enforce the current
  eligible membership and require >=3 usable, current histories per group.
- `sector_rotation_scans/cluster_coverage.json` drives the page's coverage,
  pending-stock reasons, description retries, membership changes and dates.
  Company caches stay local. Monthly runner now checks native Python exits and
  uses the same maintenance logic; its existing schedule remains unchanged.
- Full external refresh completed 2026-11-26, verified by native exit 0 and
  `CLUSTER_FULL_REFRESH_FINISHED` in `logs/cluster_full_refresh_2026-11-26.log`.
  Discovered 1,477 eligible stocks; 1,465 have usable descriptions (initially
  1,251). Rebuilt 1,066 groups including singletons; 56 groups have >=3 members.
  Current local page: 29 qualifying breadth groups, 333 evaluable stocks and
  1,144 pending (1,103 lacking suitable groups, 12 needing descriptions,
  29 with price-history/peer-history gaps). HTML/report/pending parity passed.
- Monitoring caught a changed Trendlyne CSS-module class prefix. Updated the
  description selector, tested current and legacy layouts (22 focused tests
  passed), and verified a live description. Restarted only our fetch process,
  retaining cached progress. Both sources worked afterward. The log's single
  NativeCommandError entry is a model-download warning; final process exit 0.
- Weekly and monthly state now record successful 2026-W48 / 2026-11 completion.
  Twelve symbols remain in description_failures; some are TradingView aliases
  (e.g. BAJAJ_AUTO, NAM_INDIA), and others are special-series instruments.
  These remain visible as pending; symbol normalization/classification should
  be investigated before treating them as genuine description-source gaps.
  Prior monthly log
  ended mid-list without a completion marker; the daily retry path now offers
  recovery independent of that standalone monthly task.
- User authorized publishing the follow-up implementation and refreshed
  outputs on 2026-11-26. Company caches, logs and unrelated files stay local.

Updated 2026-11-26 by Codex, standalone cluster dashboard:

- `cluster_dashboard.py` reads the sector-rotation report through the existing
  dashboard parser and writes root `cluster.html`: all >=40% rising groups,
  seven existing columns, source report date and coordinated-cluster markers.
  No 20-row cap. Invalid/missing input preserves the previous page.
- `NSE_AllScanners` now runs `run_sector_rotation.ps1` before Dashboard. That
  runner refreshes the local-data sector scan, generates the cluster page,
  checks Python exit codes, then includes `cluster.html` in its output commit.
  Existing task verified weekdays at 15:35 IST. No new scheduled task.
- Local run: 25 qualifying groups; four focused tests and PowerShell syntax
  checks passed. Browser host unavailable; HTML/report parity verified.
  User authorized publishing only these changes on 2026-11-26.

Updated 2026-11-24 by Codex, ATR volatility envelope:

- Added `pine_scripts/Satya_ATR_Volatility_Envelope.pine` from the user-provided
  script. Each band is white when rising, grey when falling or flat. Original
  basis options, ATR settings, optional fill/markers and breakout alerts remain.
- Local source checks passed; TradingView compilation/visual validation pending.
  User authorized saving and pushing this and any other local Pine changes.

Updated 2026-11-24 by Codex, standalone Float Trap Guard:

- Added `pine_scripts/Satya_Float_Trap_Guard.pine` from the user-provided standalone
  script. First row places daily ADR%, ATR, ATR%, and LoD distance beside
  VAL/AVG10/V/A, with individual visibility toggles and optional spacer above.
  New cells use the existing tiny font, VAL text color and 80%-transparent
  matching backgrounds; their colors follow VAL thresholds.
  LoD distance is expressed as a percentage of daily ATR.
- ADR%, ATR%, and LoD distance default on; ATR defaults off. Range metrics are hidden
  on weekly/monthly charts. Existing float chips stay on the following row;
  second row begins MCAP, verdict/points, FFMC, FLS, TURN, F20D, EXIT, VOL.
  Original risk scoring and pane placement are preserved.
- Local source checks passed. TradingView compilation and visual validation remain
  pending. User approved the appearance and authorized commit/push on 2026-11-24.

Updated 2026-11-16 by Codex, vacation recovery and scheduler settings:

- Windows resume events confirm sleep from 2026-11-09 15:38 IST to
  2026-11-16 09:26 IST. The November 9 orchestrator resumed on November 16;
  RS Leaders and Weekly RS/WT rejected the stale November 9 benchmark.
- Refreshed breadth instrument tokens and recovered 3,115 November 6-13
  candles across 3,114 active/breadth/manual-list instruments. Final audit:
  2,722 complete, 392 with Kite source-only gaps (356 INAV, 36 others),
  zero unexplained local gaps. November 8 was an observed trading session.
- Restored breadth-history rows for November 8, 9, 11, 12 and 13; regenerated
  today's breadth dashboard and Bounce-RS. Intraday November 16 prices
  remain provisional. Recovery evidence is local in logs/recovery_2026-11-16.json.
- User approved enabling NSE_AllScanners WakeToRun and StartWhenAvailable;
  both verified true after an administrator update. Existing weekday
  15:35 IST schedule and IgnoreNew multiple-instance policy preserved.
- Fresh production rerun completed 2026-11-16 11:04 IST: 36 passed, 0 failed
  in 18m44s (logs/all_scanners_2026-11-16.log).


Updated 2026-11-05 by Codex, weekly Darvas projection:

- `pine_scripts/Weekly_Darvas_Box.pine` applies the existing Darvas rules in
  weekly context (default length 5 weeks) to a 1-day chart. Completed weeks
  is the default; a developing-week toggle allows repainting values.
- Historical green/red step lines and two reusable projections extending
  15 daily bars ahead; no alerts. Original `Darvas_Box.pine` unchanged.
- Local source checks completed; TradingView compilation and visual validation
  remain pending. User authorized commit and push on 2026-11-05.

Updated 2026-11-03 by Codex, upcoming first daily ZLEMA25 turn-up price:

- `pine_scripts/ZLEMA25_Uptrend_Price.pine` is a standalone 1D indicator for
  any stock. While the last confirmed ZLEMA25 slope is flat/falling, it shows
  the first tradable close strictly above `(base ZLEMA + lagged close) / 2`
  required to start a new uptrend. Open candle: today's trigger uses prior
  ZLEMA and close[12]. Closed candle: next-session trigger uses current ZLEMA
  and close[11]. Fixed close-based EMA25 of lag-adjusted close (lag 12).
- Aqua horizontal line extends from the latest candle 14 calendar days ahead;
  label names today's/next session's minimum closing price. Hidden if the last
  confirmed slope is rising, as that would be continuation rather than a first
  up candle. Recalculates daily, not a fixed two-week price prediction.
- Original `ZLEMA25_Trend_Labels.pine` unchanged. Five local checks in
  `tests/test_zlema25_trigger_pine.py` pass; TradingView compilation and visual
  verification pending. Unrelated worktree changes preserved.

Last reviewed by Codex: 2026-08-28.
Last reviewed by Claude Code: 2026-09-02 (see "Current Worktree State" below).

This repository is a Windows-first scanner and dashboard suite for NSE and US equities. It is actively maintained by multiple agents, especially Claude Code and Codex. Treat this file as the neutral takeover map; `CLAUDE.md` remains the deeper scanner operations manual.

## Current Worktree State

Updated 2026-10-28 by Codex, weekly RS EMA21 + WT1 uptrend scanner:

- `weekly_rs_wt_scanner.py` uses the same NSE universe query as RS Leaders:
  common equity, price > Rs50, market cap Rs1,000 crore to Rs5 lakh crore.
  Aggregate weekly OHLCV first, including the developing week. Require both
  weekly EMA21(stock close / NIFTY MIDSML 400 close * 1000) and weekly price
  WaveTrend WT1 (HLC3, channel EMA10, smoothing EMA21) strictly above their prior
  weekly values. Use the existing WaveTrendCalculator and adjust=False EMA.
- No 52-week-high proximity, daily EMA200, float, liquidity, WT zero-line or
  WT2 gate. No manual-list bypass. Minimum 22 observed weekly bars, with up to
  1,500 daily bars loaded via ohlc_db. Weekly candles use their actual final
  observed session as the date, including partial weeks, so chart freshness
  matches actual price data. Missing/invalid prices, stale stocks, or missing
  sessions against benchmark history are named in the report's exclusion list.
- Outputs: `weekly_rs_wt_scans/weekly_rs_wt_scans.md` (all qualifiers, indicator
  values, slopes, TradingView block) and `dashboard/weekly_rs_wt.html` (weekly
  industry-grouped candles with RS EMA21 and WT panes). The shared renderer is
  reused unchanged; 52W High is an optional hidden overlay, never a scan gate.
- `run_weekly_rs_wt_scanner.ps1` is called after RS_Leaders in NSE_AllScanners.
  It propagates scanner failures, commits only these two outputs, and uses the
  standard push retry helper. No new scheduled task. Manual generation:
  `python weekly_rs_wt_scanner.py` (public TradingView query, local OHLC only).
  Invalid/missing/stale benchmark (more than four calendar days old or behind
  latest DB date), empty universe, no usable stock histories, or a qualifying
  chart-render failure preserves prior outputs. Valid zero qualifiers clears
  both artifacts with a current empty report/dashboard.
- Live test: prices 2026-10-28; universe 1,442; evaluated 996; qualified 87;
  excluded 446 (266 session gaps/mismatch, 119 stale, 48 missing, 6 invalid OHLC,
  7 short histories). All 87 report/chart symbols and positive indicator slopes
  verified; 38 qualifiers have WT1 below zero. 19 new focused tests; 670 total
  tests passed with five pre-existing pandas warnings. PowerShell parser and
  generated chart JavaScript syntax passed. Browser preview was unavailable in
  this session. Existing breadth CSV, IPO scanner and .superpowers edits retained.

Updated 2026-10-28 by Codex, multi-period RS leaders:

- `rs_leaders_scanner.py` ranks the Weekly RS EMA9 / EMA55 universe (NSE common
  equities, price > Rs50, market cap Rs1,000 crore to Rs5 lakh crore) over
  5/21/63/126 NIFTY MIDSML 400 benchmark sessions. Ratio-relative return is ranked
  per period; percentile >=90 plus positive RS qualifies as leadership. Average
  ties determine percentiles; competition ties determine ranks.
- `rs_leaders_scans/rs_leaders_latest.md` contains 4/4 through 1/4 leader groups,
  per-period TradingView blocks, top-25 previews, full rankings and exclusions.
  `dashboard/rs_leaders.html` provides numeric sorting, search, period/overlap
  filters, industry, 30-bar turnover and rank changes. No EMA/liquidity gate.
- `rs_leaders_scans/rs_leaders_latest.json` retains prior report ranks. Same-date
  reruns preserve the previous price-date baseline. Missing sessions yield N/A
  per window; stale stocks are excluded. Missing/invalid/stale benchmark, empty
  universe or no usable stock data fails before replacing outputs. Production
  requires 127 benchmark sessions; benchmark must match the latest DB date and
  be no more than four calendar days old. Display actual price date, including
  on weekends/holidays. Prices are not independently corporate-action audited.
- `run_rs_leaders_scanner.ps1` runs after RS_WeeklyEMA9 in `run_all_scanners.ps1`,
  propagates Python failures, and commits/pushes only its three outputs through
  the existing git retry helper. Manual generation: `python rs_leaders_scanner.py`
  (public TradingView universe request, existing local OHLC; no Kite fetch).
- Initial live run: price date 2026-10-28, universe 1,442, ranked 1,266; exclusions
  119 stale, 48 missing, 9 insufficient history. Leaders: 127/114/112/104 by
  period; 12 stocks qualified for 4/4. Final full-suite check: 651 passed (five
  existing pandas warnings); 12 focused tests include Node sorting/filter checks.
  PowerShell parser passed. Actual generated dashboard verified: all 1,266 ranks
  match stored state; period/group filters, search and numeric sorting passed in
  Node. Browser visual preview unavailable. Existing breadth CSV and IPO scanner
  edits preserved. NSE_AllScanners enabled weekday 15:35 task verified to invoke
  this runner; no separate scheduled task is needed.

Updated 2026-10-07 by Codex, fixed chart-header summary:

- The shared chart renderer shows total charted symbols and the latest embedded
  candle date in the sticky Up/Down color controls bar. The date is price-data
  freshness, not dashboard generation time; empty pages show `unavailable`.
- Updated `dashboard/ipo.html`, `dashboard/charts.html`, and
  `dashboard/near_52w_high_charts.html` without changing embedded records.
  Focused renderer checks: 119 passed.

Updated 2026-10-07 by Codex, daily NSE EQ IPO discovery:

- `ipo_watchlist_updater.py` reads the public NSE upcoming-issues IPO JSON feed,
  filters strictly on `series == EQ`, and appends missing symbols to both
  `new_listings.txt` and `ipo_listings.txt`, preserving manual entries and headers.
- `run_all_scanners.ps1` runs `run_ipo_watchlist_updater.ps1` before FetchData
  on the existing weekday 15:35 IST schedule. Fetch/parse failures mark this step
  failed but the remaining pipeline continues with the existing lists.
- The runner commits only the two watchlists when changed and pushes immediately.
  No automatic removals or historical IPO backfill. Today's live feed had no EQ
  issues; both lists were unchanged. Ten focused tests and PowerShell syntax pass.

Updated 2026-10-07 by Codex, IPO chart parity:

- `ipo_chart_dashboard.py` matches `charts.html` with alphabetical industry grouping
  and default-visible WaveTrend pane, Darvas Box overlay, and 52W High line.
- IPO symbol source, weekly RS EMA9 gate, and five-bar minimum remain unchanged.
- Regenerated `dashboard/ipo.html` (66 symbols) and `dashboard/charts.html`
  (152 symbols) from local OHLC history; focused renderer checks: 117 passed.

Updated 2026-10-02 by Codex, chart overlay defaults:

- `tradingview_watchlist_dashboard.py` enables 52W High by default in `dashboard/charts.html`.
- `near_52w_high_chart_dashboard.py` enables the shared default-on Darvas Box overlay, matching `charts.html` (length 5, green top/red bottom).
- Refreshed the public TradingView watchlist and Near-52W-High scanner report, then regenerated both pages using local OHLC history.


Updated 2026-09-30 by Codex, Darvas price overlay:

- `dashboard/charts.html` has a default-on Darvas Box toggle for green top and red
  bottom lines, fixed length 5, matching `pine_scripts/Darvas_Box.pine`.
- Shared renderer computes from embedded OHLC bars; `darvas_enabled=True` opts
  in from `tradingview_watchlist_dashboard.py`. Other dashboards default off
  without exposing the control. No lines before first confirmation.
- Existing page regenerated from its embedded records, preserving its date and
  prices without fetching data. Node tests cover confirmation, equal highs,
  restart timing, frozen boundaries, and toggling both lines without duplicates.


Updated 2026-09-21 by Codex, TradingView watchlist WaveTrend pane:

- `tradingview_watchlist_dashboard.py` uses shared watchlist `156673566` and opts
  into a default-visible WT pane below RS in `dashboard/charts.html`.
- The pane reuses `WaveTrendCalculator` with price HLC3, EMA10/EMA21/SMA4, matching
  `pine_scripts/Satya_All_Panel.pine`. WT1 is aqua, WT2 orange; all bull/bear
  crosses appear as lime/red arrows. Reference levels are 0, +/-53 and +/-60;
  no histogram. The independent WT Pane toggle hides/restores existing panes.
- Price/RS/WT crosshairs synchronize using each series' value at the selected
  date. WT follows price logical ranges; shared axis widths align the panes.
  WT autoscaling includes +/-60 while preserving wider indicator extremes.
- Shared data/rendering options default off for other dashboard callers.
  Existing `NSE_AllScanners` integration regenerates/publishes the WT pane daily.
- Verification includes independent Pine-formula tests, flat-price warmup,
  generated JavaScript tests for levels, markers, crosshairs, axes and toggles.
  Browser visual inspection is pending because no browser is connected.

Updated 2026-09-18 by Codex, US weekly near-52-week-high charts:

- `us_near_52w_high_chart_dashboard.py` selects the existing US universe (NYSE/NASDAQ
  common stocks, $300M-$10B, price > $5, average 10-day volume > 300K), loads via
  `us_ohlc_db`, and aggregates Monday-labelled weekly OHLCV including partial weeks.
- Eligibility: 52 observed weeks, close within 30% of rolling 52-week HIGH and
  strictly above weekly EMA40. SPY is informational RS, not an inclusion gate.
  No NSE float filters or manual new-listings list applies.
- Outputs: `dashboard/us_near_52w_high_charts.html` and
  `us_near_52w_high_scans/us_near_52w_high_scans.md`. Page shows actual US price date,
  generation date, weekly changes, weekly TradingView links, and existing chart
  layers. EMA40 is available in the EMA controls. Existing ~2-year history means
  EMA200 weekly is unavailable until 200 weekly bars exist; no fabricated history.
- Shared renderer adds opt-in weekly presentation and cross-exchange RS support;
  daily dashboards retain their defaults. Weekly EMA overlays match pandas
  `ewm(adjust=False)` used in selection.
- `run_all_scanners.ps1` runs `US_Near52WWeekly` immediately after successful
  `US_FetchData`. New runner publishes only its two outputs. US fetch runner now
  propagates Python failures. Existing enabled `NSE_AllScanners` task points at
  this orchestrator, weekdays 15:35 IST; no separate scheduled task was added.
- Run manually: `python us_near_52w_high_chart_dashboard.py` (live TradingView
  membership, existing local US prices). Missing/stale SPY or total missing stock
  data fails without replacing the page. `exchange-calendars` validates the latest
  completed NYSE session across holidays, US time zones and early closes.
  Stocks lacking the SPY reference session
  are excluded. Valid zero qualifiers writes an empty current page.
- Verified: 138 focused / 614 full tests passed, PowerShell syntax passed. Real run
  charted 588 of 1,458 universe stocks through 2026-09-17. Browser visual check was
  unavailable (no connected browser); embedded data and Node tests were verified.


Updated 2026-09-02 by Claude Code, manual new-listings watchlist in near_52w_high:

- `new_listings.txt` (repo root, git-tracked, empty starter with format comments): one NSE symbol per line, user-maintained by hand -- no listing-date data exists anywhere reliable (TradingView's `ipo_date` field is unpopulated for every NSE stock, verified live), so this is deliberately not automated.
- `near_52w_high_scanner.py`: after the normal gated watchlist pass, reads this file, drops symbols already qualifying on their own (`dedupe_new_listings`, prevents double-listing once a stock ages into a real bucket), and adds each remaining one to a new always-shown "New Listings" section via `analyse_new_listing()` -- no gate at all (no 260-bar floor, no 30%-band, no EMA200 check), just close/day-change/bars-tracked/circuit. New `NEW_LISTING_LABEL = "NEW LISTING"` bucket, included in both the top TV-paste block and its own bottom copy-block, same pattern as the pct-distance buckets.
- `near_52w_high_chart_dashboard.py`: new listings need a much lower bar floor to actually render as a chart (5 bars vs the page's normal 260). `split_buckets_by_kind()` separates the parsed buckets, and `build_chart_data()` is called twice (normal min_bars=260, new-listing min_bars=5) with results merged before `build_html()`. The "NEW LISTING" bucket label reuses the existing badge-rendering path with no new dashboard rendering code.
- TDD: 17 new tests (scanner: read/dedupe/analyse/markdown-section; dashboard: bucket-split/label-recognition). Full suite 589/589. Live end-to-end verified with a real short-history symbol (MEESHO, 181 bars) added temporarily -- scanner listed it, dashboard charted it with the correct badge and bar count -- then reverted `new_listings.txt` to its empty starter state before commit.

Updated 2026-09-02 by Claude Code, RS sub-pane (Line + EMA9 + EMA21 + Weekly EMA9):

- `union_chart_dashboard.py`'s shared renderer gained a second, synced chart instance per card (Lightweight Charts v4.1.3 bundled has no native multi-pane support, so this is a separate `createChart` in a new `.rs-pane-wrap` div below the price chart, one-way time-scale synced from the main chart via `subscribeVisibleLogicalRangeChange`). Plots 4 series -- pine parity with `pine_scripts/Satya RS Line vs 21 EMA.txt`: raw RS Line (blue/red stepline), RS EMA9 (aqua/purple), RS EMA21 (blue/red), Weekly RS EMA9 (white/gray stepline, flat within each week, stepping at week boundaries). Benchmark uniformly NIFTY MIDSML 400 (not the pine script's hardcoded Nifty50-vs-rest special case, by design decision -- avoids a manually-maintained constituent list).
- `compute_rs_pane_series(df, bench_df)`: refactored the bench-alignment logic shared with `compute_rs_transition_kinds` into `_daily_rs_line()`. `_weekly_rs_ema9_per_bar()` vectorizes the weekly-resample-then-broadcast-to-daily-bars step via `groupby(PeriodIndex(freq="W")).last()` -> `ewm` -> `reindex`. New `record["rs_pane"]` field (dict of 4 arrays, or `None` fail-open when no benchmark).
- New "RS Pane" toggle, **default ON** (only overlay defaulted on besides 52W High) -- the chart instance always builds alongside the main chart (mirrors the volume-series precedent: always created, toggle only flips `.hidden` on the wrapper div; a `ResizeObserver` already on the wrapper self-heals sizing when un-hidden, so no manual resize call needed in the toggle handler).
- TDD: 10 Python tests (hand-verified weekly-EMA-step-at-boundary fixture: 2 business weeks, flat within each, ewm across the boundary) + 6 Node-executed JS tests. Full suite 566/566. Live-verified on `charts.html` (199/199 NSE records carry valid, correctly-sized `rs_pane` data).
- Also this session (separate commits, same day): 52W-High line extended 15 weekdays flat into the future; RS Transitions dots switched from the library's `setMarkers` (uncontrollable pixel size) to a DOM-overlay sized directly from live bar spacing, now behind its own toggle (default off); chart canvas backgrounds set pure black with grid lines removed; card min-width bumped to 640px; default chart view walked down 12mo -> 9mo -> 6mo chasing candle-compression feedback.

Updated 2026-08-31 by Claude Code, RS transition markers + 1-year default chart view:

- `union_chart_dashboard.py`'s shared renderer (used by `union_charts.html`, `charts.html`, `near_52w_high_charts.html`) gained `compute_rs_transition_kinds(df, bench_df)`: daily RS Line (`close / NIFTY MIDSML 400 close * 1000`) crossing its own 9-EMA, parity with `pine_scripts/Satya EMAs.txt`'s `transition`/`transitionToWeak`. Rendered as Lightweight Charts native markers (lime circle below-bar on weak->strong, red circle above-bar on strong->weak), always-on (no toggle, matches PPV/WT precedent and the pine script's unconditional plot). Fail-open on missing/short benchmark data (all-None, chart still renders); on the mixed-exchange `charts.html`, RS signals are skipped for non-NSE symbols (NIFTY MIDSML 400 isn't a meaningful benchmark for US stocks) via `symbol_exchange`.
- `build_chart_data()` gained an optional `bench_df` param -> new `rs_signals` field per record (parallel to `signals`, independent of the PPV/WT candle-recolor system). All 3 dashboards' `main()` now load `NIFTY MIDSML 400` (`BENCH_SYM`) via `load_ohlc_many` and pass it through.
- Renamed `sixMonthCutoff` -> `oneYearCutoff` (6 -> 12 month offset): the default visible chart window is now the trailing 12 months instead of 6, so the 52W-High blue line's flat history is actually visible instead of mostly cropped off. Underlying loaded OHLCV range (LOOKBACK, 250-400 bars depending on dashboard) was already >= 1 year on 2 of 3 pages and unchanged.
- TDD: 9 new focused tests (Python crossover/crossunder logic + fail-open paths, Node-executed JS marker-building/wiring, cutoff-rename). Full suite 544/544 passing. Live-verified on `charts.html` (194 charted) and `near_52w_high_charts.html` (316 charted); `union_charts.html` regeneration was skipped this session because its upstream `ema55_cross_scans.md` was stale (3 days old) -- code path already covered by the same shared-renderer tests, will pick up on next scheduled run.

Updated 2026-08-28 by Codex, Union Watchlist 30-day liquidity gate production verification:

- The inclusive Union Watchlist now applies `Avg Volume 30D × latest close >= ₹10 Cr` before confluence tiers are calculated; standalone scanner eligibility and output remain unchanged.
- Missing, stale, short, or invalid OHLCV remains fail-open and is named in the Union warning; verified symbols below the threshold are excluded.
- Verification: 77/77 focused EMA55/dashboard tests and 505/505 full-suite tests passed; the full suite emitted the five established pandas `FutureWarning`s in `breadth_monitor` tests. `git diff --check` passed.
- Existing EMA55 report and Union dashboard artifacts were preserved: all four upstream source headings are `2026-08-27`, not the required `2026-08-28`, and `ohlc_db.latest_date()` returned `None` in this worktree. No live scanner or dashboard generation was run and no generated artifact changed.

Updated 2026-08-27 by Codex, compact WaveTrend repaint colors:

- Union-chart WaveTrend bull-cross candles now repaint lime `#76FF03`; bear-cross candles remain yellow `#FDD835` for stronger compact-chart separation.
- WaveTrend calculations, WaveTrend-over-Pocket-Pivot precedence, and all other overlays are unchanged.
- TDD evidence: the focused color contract failed against the old white bull mapping and passed after the one-line source change; all 53 union-dashboard tests and all 495 repository tests passed (five pre-existing pandas FutureWarnings).
- The artifact received a renderer-only update. Its 2026-08-27 title, embedded-data SHA-256 `3df30913702616bc5ff1010aa43fd95d6fd4122e93dc8e4056b0e9cf2b1476bd`, 749 records, and 3,958 coil boxes are unchanged.

Updated 2026-08-27 by Codex, Union Chart mobile layout and ZLEMA25 overlay:

- `union_chart_dashboard.py` now starts with the configurable EMA group hidden and adds an independent, default-off `ZLEMA25` switch. ZLEMA25 uses the Satya/Pine lag-adjusted close formula (`lag = 12`) with recursive EMA seeding, a step line, white rising segments, and red flat/falling segments.
- Chart cards now use a 440px auto-fit minimum and a 330-400px responsive chart height. Card headers place the daily percentage at left, tier in the center, and a 44px-high TradingView symbol link at right for phone/tablet thumb access.
- TDD evidence: eight targeted contracts failed before implementation and passed afterward; all 53 union-dashboard tests and all 495 repository tests passed (five pre-existing pandas FutureWarnings in breadth-monitor tests).
- At local integration, `main` already carried a newer 2026-08-27 generated dashboard. The feature renderer was applied around that dataset without regenerating market data; its embedded data SHA-256 remains `3df30913702616bc5ff1010aa43fd95d6fd4122e93dc8e4056b0e9cf2b1476bd`, with 749 records and 3,958 coil boxes.

Updated 2026-08-27 by Codex, Chrome inside-bar coil rendering fix:

- `union_chart_dashboard.py` now defers coil overlays for two animation frames after initial chart creation, visible-range changes, and resizing so Chrome has settled its time and price scales before coordinate conversion.
- The coil overlay has an explicit `z-index: 2`, keeping its high/low box above the Lightweight Charts canvases without intercepting pointer or touch input.
- TDD evidence: both new Chrome layout/stacking contracts failed before the implementation and passed after it; all 46 focused union-dashboard tests and all 488 repository tests passed (five pre-existing pandas FutureWarnings in breadth-monitor tests). `git diff --check` passed.
- The union report is dated 2026-08-26, so no market-data regeneration was attempted on 2026-08-27. The existing 2026-08-26 dashboard artifact received only the renderer patch and retains all 768 records and 4,056 computed coil boxes.

Updated 2026-08-26 by Codex, Union Watchlist Chart Dashboard signal integration:

- `union_chart_dashboard.py` renders historical PPV, WaveTrend bull/bear, and Satya EMA two-inside-bar coil annotations; it defaults to TradingView-industry grouping and supports current-day highest/lowest flat sorts with a local industry-cache fallback.
- The dashboard defaults to its fixed six-month view, with page-level Interactive, EMA, and default-off Volume controls; its grid adapts from one phone column through tablet to auto-fit desktop while page scrolling remains available over charts.
- Verification: 44/44 focused union-dashboard tests, 32/32 shared WaveTrend regression tests, and 486/486 full-suite tests passed on 2026-08-26 (five pre-existing pandas FutureWarnings in breadth-monitor tests). `git diff --check` passed after the final documentation and artifact checks.
- Live dashboard generation was not run against upstream scanners: `ema55_cross_scans/ema55_cross_scans.md` is dated 2026-08-25 while the run date is 2026-08-26. `python union_chart_dashboard.py` issued its established stale-input `SKIP` and preserved the existing artifact rather than publishing stale data. The existing `dashboard/union_charts.html` was 10,802,959 bytes at 2026-08-26 13:45 IST and carries the 2026-08-25 title date.
- Industry status for this handoff is not refreshed live because stale union input exits before OHLC/industry lookup. Static generation and deterministic tests cover the cache fallback. Manual browser/device checks remain pending: phone/tablet/desktop layout and scroll behavior, interactive pan/pinch, fixed-mode reset/future slots, reorder persistence, EMA/volume visibility, and visual signal/coil rendering.

Updated 2026-08-24 by Codex, five-source EMA55 union watchlist:

- `ema55_cross_scanner.py` now reads the complete qualifying list from `rs_weekly_scans/rs_weekly_ema9_scans.md` as a fifth equal confluence source alongside EMA25 ZL, EMA55 Cross, Minervini Trend Template, and Trend Scanner.
- The union heading names Weekly RS EMA9 and dynamic tiers now render as `ALL 5` / `4 OF 5` / `3 OF 5` / `2 OF 5` / `1 ONLY` when all sources are fresh; the established stale/missing-source degradation remains unchanged.
- The existing scheduler order already runs `RS_WeeklyEMA9` before `EMA55_Cross`, so no PowerShell change was needed. Current Weekly RS parsing returned all 597 qualifying symbols.
- Verification on 2026-08-24: focused EMA55 tests 14/14, full suite 463/463, and `git diff --check` passed. The tracked EMA55 report was not regenerated because EMA25 ZL, Minervini, and Trend outputs were stale before today's scheduled scans; the next normal pipeline run will write a genuine five-source union.

Updated 2026-08-24 by Codex, weekly RS EMA9 slope-only scanner:

- `rs_weekly_ema9_scanner.py` now qualifies stocks solely when weekly RS EMA9 is flat or rising versus the prior week within `SLOPE_EPS`; daily RS no longer has to be above the weekly EMA9.
- Trend age is now the consecutive number of non-falling weekly EMA9 transitions, reported as `Age(w)`. The current partial week remains included.
- The TradingView universe now matches the EMA55 market-cap range: NSE common equity, price above Rs50, market cap Rs1,000 Cr through Rs5 lakh Cr. EMA55 signal and float gates were not added.
- Existing latest/dated reports, state, history CSV/HTML, PowerShell runner, and `RS_WeeklyEMA9` orchestration entry remain in place.
- Verification on 2026-08-24: focused weekly-RS tests 9/9, full suite 460/460, and a live TradingView/local-OHLC run completed over 1,426 watchlist stocks with 597 qualifying and 46 new entrants.
- Live output: `rs_weekly_scans/rs_weekly_ema9_scans.md` and `rs_weekly_scans/rs_weekly_ema9_scans_2026-08-24.md`.

Updated 2026-07-20 by Codex, NSE F&O ZLEMA25 EMA25-parity scanner:

- Reworked `fno_zlema25_scanner.py` into a thin adapter over `ema25_zl_scanner.py`. The authoritative source remains NSE `SECURITIES IN F&O` through `fno_universe.py`; candidates are intersected with the broad TradingView price/market-cap eligibility list, so non-F&O symbols cannot enter.
- F&O symbols now use the broad scanner's daily RS EMA21 gate, float hard gate, squeeze, SAFE/CAUTION, liquidity, weekly-RS, Strong Start/RVOL, CMF, delivery, labels, and circuit-limit enrichment.
- The report now has exclusive current `ZLEMA25 Uptrend` and `ZLEMA25 Downtrend` tables. Each direction has its own capped 60-bar age and price change from the close before its turn; exact-flat slopes are counted separately. Both directions receive symmetric, direction-prefixed TradingView age buckets.
- `ema25_zl_scanner.py` gained backward-compatible direction-aware turn statistics and optional directional report rendering. Its default broad Rising/Watch report contract remains unchanged.
- `run_fno_zlema25_scanner.ps1` now checks `$LASTEXITCODE` and stops before git publish when Python fails. F&O report writes force LF line endings so tracked output passes `git diff --check` on Windows.
- Live run on 2026-07-20: NSE endpoint returned 404 and the established stale cache fallback supplied 209 F&O symbols; 192 passed TradingView eligibility, 81 passed analysis gates, with 80 uptrends, 1 downtrend (`NUVAMA`, age `3d`), and 0 flat.
- Verification: 9/9 focused F&O tests, 32/32 related NIFTY 50 scanner tests, full suite 401/401, PowerShell parse, live network/local-OHLC scan, and `git diff --check` passed. Design: `docs/superpowers/specs/2026-07-20-fno-zlema25-ema25-parity-design.md`; plan: `docs/superpowers/plans/2026-07-20-fno-zlema25-ema25-parity.md`.

Updated 2026-07-17 by Codex, NIFTY 50 daily ZLEMA25 trend-age scanner:

- Added `nifty50_zlema25_scanner.py`, a dedicated no-exclusion-gate scan of the current NIFTY 50 universe. It refreshes the official NSE constituent CSV, validates exactly 50 unique symbols, and falls back to the atomically cached `data/nifty50_constituents.csv`.
- Daily ZLEMA25 uses the existing `ema25_zl_scanner.py` formula. Strict rising/falling slopes produce separate uptrend/downtrend tables; exact equality is flat. Age is the full consecutive trading-bar run, resets to `1d` at a direction change, and sorts ascending then by symbol.
- Output `nifty50_zlema25_scans/nifty50_zlema25_scans.md` includes separate direction tables plus symmetric `1d`, `2d`, `3d`, `4-5d`, `6-10d`, `11-15d`, and `15d+` TradingView watchlists. Informational liquidity/CMF/delivery, squeeze, labels, and circuit columns never exclude a constituent.
- Added `run_nifty50_zlema25_scanner.ps1` and registered `NIFTY50_ZLEMA25` in `run_all_scanners.ps1` immediately after `EMA25_ZL`. The runner stops on scanner failure and stages only the generated report plus validated constituent cache.
- Added `tests/test_nifty50_zlema25_scanner.py`. Final verification: 32/32 focused scanner tests passed, 15/15 related daily-ZLEMA backtest regression tests passed, all PowerShell files parsed, and `git diff --check` was clean.
- Live local-OHLC run on 2026-07-17 used `NSE refresh`: requested 50, analysed 50, skipped 0, flat 0, uptrend 25, downtrend 25. Rerun with `python nifty50_zlema25_scanner.py` after the normal OHLC refresh.
- Feature commits: `c8b299d`, `a4b531f`, `deaa18e`, `aa8d864`; documentation/report handoff follows in the next commit. Design: `docs/superpowers/specs/2026-07-17-nifty50-zlema25-trend-scanner-design.md`; plan: `docs/superpowers/plans/2026-07-17-nifty50-zlema25-trend-scanner.md`.

Updated 2026-07-16 by Codex, ATR Bible Pine suite takeover:

- Resumed Claude Code's implementation plan at Task 3 after commits `3749514` and `4fff336` completed the overlay calculations, visuals, stop/target lines, and dashboard.
- `pine_scripts/ATR_Bible_Overlay.pine` now has all 7 pipe-format alert conditions with hidden plot placeholders. Circuit-suspect bars suppress ATR-derived stop/target/sizing output, and disabling the dashboard clears its persistent table.
- Added `pine_scripts/ATR_Bible_Panel.pine`: ATR(10)/ATR(50) lines and fill, CR state line and zones, ATR-delta histogram, and current verdict label.
- Added `tests/test_atr_bible_pine.py` for suite structure, alert coverage, overlay/panel input parity, dashboard hiding, and circuit-day trade-math suppression. Focused result: 5/5 passed.
- Added the required SEBI disclaimer to the source spec and implementation plan. Local static review is complete; final Pine syntax and visual behavior still require pasting both scripts into TradingView. The source spec remains untracked until this task is committed.

Updated 2026-07-15 by Claude Code, ZLEMA25 Trend Labels stats box (commit `c523062`):

- `pine_scripts/ZLEMA25_Trend_Labels.pine` — new middle-right stats table: ZLEMA25 + EMA20
  current-uptrend age (bars) and % since trend start; `—` when a line is not rising. EMA20
  stats mirror the ZLEMA25 convention (% base = close of bar before turn-up bar). Vertical
  nudge via "Empty rows above/below" pad inputs (pad cells use `" "` — empty text collapses
  to zero height). Existing labels/barcolor untouched. Pending: user compile/visual check on
  TradingView. Spec: `docs/superpowers/specs/2026-07-15-zlema25-stats-box-design.md`.

Updated 2026-07-15 by Claude Code, EMA25 ZL scanner WT-parity symbol tags:

- `ema25_zl_scanner.py` brought on par with `wt_bullcross_scanner.py` info density:
  - Float trap hard gate (`float_gate.py`): watchlist now selects `float_shares_outstanding`,
    `get_watchlist()` returns `(symbols, float_map)`, ⛔ AVOID stocks dropped from scan.
  - Symbol sub-line extras (order): trap label (✓ SAFE / ⚠ CAUTION, n/a hidden) · `liq_tag`
    (was computed but never rendered — dead data, now shown) · 📶W9 (weekly RS EMA9 gate,
    via new `_weekly_rs_gate()` — extracted from `_rs_gate()`'s weekly branch, mirrors
    `wt_bullcross_scanner._rs_weekly_gate()`) · 🚀SS / RVOL8x (`_rvol_ss()` copied from WT
    scanner, Pine parity) · CMF · DEL% (already there).
  - WT-specific columns NOT ported (cross-type, divergence, weekly WT zone, Erly, RS%, C/AvgC).
  - Scan-definition header documents float gate + tag legend. README scanner entry updated.

Updated 2026-07-14 by Claude Code, ZLEMA25 trend labels Pine:

- `pine_scripts/ZLEMA25_Trend_Labels.pine` — new standalone overlay. ZLEMA25 line + label on every completed uptrend segment (days + % at last rising bar, silver) plus live label for current uptrend (white). % base = close before turn-up candle, same as scanner ZL Chg% reference. `max_labels_count=500`.

Updated 2026-07-14 by Claude Code, EMA25 ZL watchlist buckets:

- `ema25_zl_scanner.py` `build_markdown()`: top-of-page combined block replaced by a single TV-importable watchlist using `###SECTION` separators (TradingView paste format) by ZL days since turn-up: 1d / 2d / 3d / 4-5d / 6-10d / 11-15d / 15d+ plus WATCH. Bottom "TradingView Watchlists" per-bucket copy blocks retained (rising set only; empty buckets skipped). Today's output regenerated. README scanner entry updated.

Updated 2026-07-14 by Claude Code, footprint scanner cwd fix (commit `2fad056`):

- `run_institutional_footprint_scanner.ps1` now does `Set-Location $ROOT` before invoking python. The `NSE_FetchDelivery` scheduled task has no `WorkingDirectory`, so runs since 2026-07-10 started in `C:\Windows\System32` and died on `PermissionError: Access is denied: 'footprint_scans'` (scanner uses repo-relative paths). Last good output was `footprint_scans/footprint_2026-07-09.*`; tonight's 6:15 PM run is the real verification.
- Known-but-unfixed: breadth monitor runs twice daily (AllScanners trailing trigger + unconditional 5:30 PM fallback trigger on `NSE_BreadthMonitor`). Harmless - history upsert is idempotent - just redundant compute.

Updated 2026-07-13 by Codex, daily ZLEMA25 + weekly RS EMA9 backtest:

- Added `backtest_daily_zlema25_weekly_rs.py`, a no-look-ahead local-OHLC backtest using `NIFTY MIDSML 400` as benchmark.
- Entry: first daily ZLEMA25 turn-up while daily RS is above a rising partial-week RS EMA9. Exit: first daily ZLEMA25 downturn or weekly RS EMA9 no longer rising, at close.
- Initial run covers TRIVENI, CARTRADE, and KIRLOSENG from 2021-08-20 through 2026-07-13.
- Actual results: TRIVENI 48 completed trades / 27.08% win rate / -18.37% compounded return; CARTRADE 40 / 25.00% / 22.49%; KIRLOSENG 57 / 36.84% / 350.56%; combined 145 / 30.34% / 350.47%, with one open KIRLOSENG trade excluded from completed-trade statistics. The combined 350.47% compounded figure is a strategy-sequence diagnostic, not a realizable portfolio return, because trades across the three stocks overlap.
- Outputs: `backtest_results/daily_zlema25_weekly_rs_trades.csv`, `daily_zlema25_weekly_rs_open.csv`, and disclaimer-compliant `daily_zlema25_weekly_rs_summary.md`.
- Re-run: `python backtest_daily_zlema25_weekly_rs.py TRIVENI CARTRADE KIRLOSENG --start 2021-08-20 --end 2026-07-13`.
- Verification: CSV arithmetic/holding-period assertions passed; focused tests passed 15/15 and the full suite passed 355/355 on 2026-07-13.

Updated 2026-07-07 by Claude Code, after merging `feat/consolidation-panel-pine` to `main` (pushed to origin, commits `ef160f7`, `4820956`):

- Working tree is clean as of this write — no pending modified/untracked files from this session.
- `pine_scripts/Consolidation_Panel.pine` — **done**. Sec 12 Indicator 1 (Consolidation Tracker Phase 6, second of two Pine companions). Built via subagent-driven-development from `docs/superpowers/plans/2026-07-07-consolidation-panel-pine.md` (2 tasks, both task-reviewed + final whole-branch reviewed, verdict READY TO MERGE, no fixes needed). Companion to the already-existing `pine_scripts/Consolidation_PreBreak_Alerts.pine` (Indicator 2). Both Pine indicators for Sec 12 are now complete.
- The previously-untracked `pine_scripts/Monthly_HL_projection.pine` diff (high/low projection lines → close projection lines), `research/consolidation_capital_efficiency_spec.md`, and `research/nse_institutional_footprint_plan_spec.md` are now committed to `main` (commit `4820956`), along with `AGENTS.md`/`HANDOFF.md` themselves.
- Consolidation spec (`research/consolidation_capital_efficiency_spec.md`) remaining open items: Phase 7 `research/half_life_backtest.py` (not started — no `expected_annualized` ranking metric yet); wiring `capital/time_stops.py`/`capital/slots.py` to live positions (both exist but nothing calls them — needs a `signals.db` position tracker first, doesn't exist by design).

Updated 2026-07-07 by Codex, institutional footprint scanner work:

- `research/nse_institutional_footprint_plan_spec.md` was rewritten from greenfield app to repo-native scanner spec and now includes the required `SEBI registered` disclaimer.
- `institutional_footprint_scanner.py` added as a root-level EOD scanner. It reuses `ohlc_db.py`, `fetch_delivery.py` data, `capital/regime_throttle.py`, and `disclaimer.py`; no new DB/schema/package.
- `tests/test_institutional_footprint.py` added for pure helper/scoring behavior plus injected-data scanner/report behavior.
- Live smoke run generated `institutional_footprint_scans/institutional_footprint_latest.md` and `institutional_footprint_scans/institutional_footprint_2026-07-07.md`. Report is filtered to `ICS >= 55` / non-`IGNORE` rows to avoid universe-sized output.
- Reports include market regime, A/B/C action rank, and deployment action. Not scheduled yet. No PowerShell runner yet. Pending enhancements: optional dashboard integration, optional runner/commit flow, and calibration/backtest of ICS thresholds.
- `fetch_delivery.py` now supports resumable historical delivery backfill with `--from YYYY-MM-DD --to YYYY-MM-DD`, progress tracking in local SQLite table `delivery_backfill_progress`, and `--stats` summaries. Local backfill for `2025-01-01` through `2026-07-07` loaded 383 available trading dates / 857,541 rows; 12 dates returned NSE archive 404s.

Updated 2026-07-07 by Claude Code, institutional footprint scanner follow-up (on top of Codex's MVP above):

- Added `delivery_zscore()` alongside `delivery_percentile()` (same 252-session window, population stdev, `None` when prior window has zero variance); surfaced as `Z+n.n` in the delivery tag.
- Closed the three items Codex left pending: `build_html()` → `dashboard/institutional_footprint.html` (dark cards, vanilla-JS filter, SEBI banner/footer); dated CSV snapshot per run as the Phase-5 signal-history store (no DB table yet, per spec); `run_institutional_footprint_scanner.ps1` added (6:20 PM, after delivery fetch), not yet registered as a scheduled task.
- `CLAUDE.md` updated: run-schedule line, output-files table, architecture section for the scanner.
- Still pending: schtasks registration, ICS threshold calibration/backtest — spec explicitly says wait for real signal quality first.
- Wired `run_institutional_footprint_scanner.ps1` as a trailing step of `run_fetch_delivery.ps1` (needs today's delivery% first), test-run confirmed working end to end. Dashboard file renamed `dashboard/institutional_footprint.html` → `dashboard/footprint.html`.
- Output folder renamed `institutional_footprint_scans/` → `footprint_scans/`, files renamed `institutional_footprint_latest.md`/`institutional_footprint_YYYY-MM-DD.md`/`.csv` → `footprint_latest.md`/`footprint_YYYY-MM-DD.md`/`.csv`. `institutional_footprint_scanner.py` (script name) unchanged.

Always rerun `git status --short` before making changes because Claude Code and Codex may be working in parallel.

## High-Level Architecture

- Root-level Python scripts are scanner entry points and report generators. Many are intentionally flat scripts rather than packages.
- `ohlc_db.py` is the central NSE OHLCV read layer over `.ohlc_data/market.db`.
- `us_ohlc_db.py` is the US OHLCV read layer over `.us_ohlc_data/us_market.db`.
- `fetch_data.py` populates NSE OHLCV through Kite and writes `.ohlc_data/data_manifest.csv`.
- `fetch_us_data.py` populates US OHLCV through yfinance and writes `us_data_manifest.csv`.
- `disclaimer.py` owns mandatory Markdown and HTML disclaimer constants.
- PowerShell `run_*.ps1` files are production runners. They log to `logs/`, often auto-commit outputs, and encode scheduled-task behavior.
- Generated scan outputs live in folders such as `ema25_zl_scans/`, `zl_squeeze_scans/`, `wt_scans/`, `trend_scans/`, `bounce_rs_scans/`, and dashboard HTML files.

## Main Domains

- Circuit limits: `main.py` fetches NSE surveillance action data and writes `index.html`, `NSE_Circuit_Limits.md`, and `nse.csv`.
- NSE data layer: `fetch_data.py` plus `ohlc_db.py`; Kite credentials and token refresh are handled through `ema-compression-scanner/kite_auth.py`.
- US data layer: `fetch_us_data.py` plus `us_ohlc_db.py`; no broker auth, yfinance-based.
- Momentum and ZLEMA scanners: `momentum_scanner.py`, `momentum_rs_weekly_scanner.py`, `ema25_zl_scanner.py`, `weekly_zl_scanner.py`, `zl_squeeze_scanner.py`, `fno_zlema25_scanner.py`.
- WaveTrend and confluence: `wavetrend_scanner.py`, `wt_bullcross_scanner.py`, `wt_squeeze_dashboard.py`, `us_wt_bullcross_scanner.py`, `us_zl_squeeze_scanner.py`.
- Breadth monitor: `scanners/breadth_monitor.py`, `scanners/net_thrust_wavetrend.py`, `scanners/sma200_context.py`, and `data/breadth_history.csv`.
- Bounce-RS: `scanners/bounce_rs_scanner.py` and `run_bounce_rs_scanner.py`; depends on fresh breadth history.
- Consolidation tracker: `consolidation/` contains indicators, quality, imminence, tiers, and daily scanner orchestration.
- Institutional footprint: `institutional_footprint_scanner.py` scores broad NSE accumulation footprint from OHLCV, delivery%, CMF, volume, price structure, and RS; outputs `institutional_footprint_scans/`.
- Capital rules: `capital/` contains regime throttle, slots, time stops, and catalyst calendar utilities.
- Fundamental context and KG: `fundamental_context/`, `kg_company_summary.py`, Telegram ingestion/parser/resolver files, and company/peer tooling under `tools/`.

## Daily Operating Flow

The broad Windows orchestrator is `run_all_scanners.ps1`.

Typical sequence:

1. `run_fetch_data.ps1` refreshes Kite token and NSE OHLCV.
2. NSE scanners run from cached SQLite data.
3. `ema-compression-scanner/run_scanner.ps1` runs the EMA compression scanner.
4. WT, RS high-line, trend, circuit-limit, US fetch, US scanners, dashboards, catalyst bot, and scan status mailer run.
5. `run_all_scanners.ps1` triggers the separate scheduled task `NSE_BreadthMonitor`.
6. `run_breadth_monitor.ps1` runs `fetch_data.py --all`, updates breadth dashboard/history, then runs Bounce-RS and rebuilds WT squeeze dashboard.

`run_consolidation_scanner.ps1` is a separate consolidation tracker scheduled task and commits `results/` plus `consolidation_scans/`.

`fetch_delivery.py` can fetch one date or a resumable historical range:

```powershell
python fetch_delivery.py --date 2026-07-06
python fetch_delivery.py --from 2025-01-01 --to 2026-07-07
python fetch_delivery.py --from 2025-01-01 --to 2026-07-07 --stats
```

It writes `.ohlc_data/market.db` tables `delivery` and `delivery_backfill_progress`; the DB stays local and must not be committed.

`institutional_footprint_scanner.py` is currently manual only:

```powershell
python institutional_footprint_scanner.py
```

It calls TradingView screener for universe selection, reads OHLCV/delivery from local SQLite through `ohlc_db.py`, and writes latest+dated Markdown reports under `institutional_footprint_scans/`.

## Data and Secrets

- Local-only or ignored: `.env`, `.ohlc_data/market.db`, `.us_ohlc_data/us_market.db`, `.company_cache/`, `.telegram_session*`, `.telegram_state.json`, `logs/`, `.claude/`, `.code-index/`.
- The root `.env` exists locally and may contain credentials; do not print or commit it.
- Kite credentials expected by `ema-compression-scanner/kite_auth.py` include `KITE_API_KEY`, `KITE_API_SECRET`, `KITE_ACCESS_TOKEN`, `KITE_USER_ID`, `KITE_PASSWORD`, and `KITE_TOTP_SECRET`.
- Telegram and mail runners may rely on user-level environment variables such as `DISCORD_WEBHOOK_URL` and `GMAIL_APP_PASSWORD`.

## Tests and Quality

- Test suite lives in `tests/`.
- Preferred focused command: `python -m pytest tests/test_<area>.py -v`.
- Full suite command: `python -m pytest`.
- Lint config is `ruff.toml`; ignores `E741`, `E402`, and `E701` intentionally.
- `.pre-commit-config.yaml` exists, but hooks are disabled for this repo. Commits should use `git commit --no-verify`.
- Do not add tests to generated scan output folders. Add tests under `tests/` for pure logic and scanner orchestration behavior.

## Handoff Rules For Any Agent

- Start with `git status --short`.
- Read this file and `CLAUDE.md` before changing scanner behavior.
- Preserve existing generated-output disclaimer behavior. New Markdown or HTML files need the disclaimer.
- Keep changes narrow. Many scanner thresholds are trading-system assumptions; update docs/tests when changing them.
- For new scanners, follow existing patterns:
  - Load OHLCV through `ohlc_db.py` or `us_ohlc_db.py`.
  - Emit dated output plus latest output where established.
  - Add SEBI disclaimer to generated Markdown/HTML.
  - Add a PowerShell runner if it is intended for scheduling.
  - Add focused tests for pure indicator logic and orchestration edges.
- For Pine changes, follow existing plan files under `docs/superpowers/plans/` and validate in TradingView. Local Python tests do not validate Pine syntax.

## Active Roadmap Context

- Consolidation tracker phases 1, 2, 3, and 5 appear implemented:
  - `consolidation/indicators.py`
  - `consolidation/quality.py`
  - `consolidation/imminence.py`
  - `consolidation/tiers.py`
  - `consolidation/consolidation_scanner.py`
  - `capital/regime_throttle.py`
  - `capital/time_stops.py`
  - `capital/slots.py`
  - `capital/catalyst_calendar.py`
- Phase 6 Pine work (Sec 12) is now **complete**: `pine_scripts/Consolidation_Panel.pine` (Indicator 1, merged 2026-07-07) + `pine_scripts/Consolidation_PreBreak_Alerts.pine` (Indicator 2, pre-existing).
- Phase 7 (`research/half_life_backtest.py`) not started.
- `capital/time_stops.py` / `capital/slots.py` exist but are not wired to any live position tracker (no `signals.db` yet, by design — see spec Sec 6/9).
- Full spec is in `research/consolidation_capital_efficiency_spec.md`, now tracked on `main`.

- Institutional footprint scanner MVP exists with regime throttle and A/B/C action rank, but is not production-scheduled. Next useful items: optional HTML/dashboard integration, optional PowerShell runner/commit flow, and calibration/backtest of ICS thresholds.

## Quick Takeover Checklist

1. Run `git status --short`.
2. Inspect any file you plan to edit with `git diff -- <file>` first.
3. Confirm whether the task touches generated outputs, scanner logic, runner scripts, or Pine.
4. Run targeted tests for touched Python modules.
5. Update `HANDOFF.md` when adding a new workflow, scheduled runner, package, or active in-progress handoff item.
6. If committing, use `git commit --no-verify`.

---

*Warning: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
