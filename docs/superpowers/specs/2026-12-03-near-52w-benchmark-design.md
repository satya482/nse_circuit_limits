> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.

# Near-52W benchmark comparison

## Purpose and agreed scope
Compare the latest near-52-week scanner stocks against Nifty MidSmallcap 400 using interactive line charts. This is a historical comparison of the latest scanner cohort, not a strategy backtest or a record of returns since entry.

## Views and controls
User update: default to one chart/table per industry, with a Group by selector retaining 52W Distance as an alternative. Use existing cached TradingView industry classifications; missing/invalid labels become Unclassified, ordered last. All selections and comparison settings persist across grouping changes. Initialize offscreen charts near the viewport and dispose old instances/observers on redraw.

User update: charts and tables show only stocks with stock return strictly greater than benchmark return for the selected period (difference > 0 percentage points). Apply in both views and recalculate on period changes. Exclude ties and unavailable histories from display. Retain full membership in embedded data and scanner totals; this display rule supersedes the full-member table requirement below.

Provide Performance and Relative Strength views, opening on Performance. Use separate panels for the scanner's existing buckets, including new listings. Display all eligible stocks initially in each panel. Each panel has search, Select all, Clear, and individual symbol selection. Clearing stocks retains the benchmark reference. Symbol selections persist when switching views or periods; ineligible selections remain listed with their reason.

A shared period selector offers 1M, 3M, 6M and 1Y, default 3M. Interpret these as calendar lookbacks ending at the latest benchmark session on or before the report date; choose the first benchmark session on or after the lookback boundary. Display the actual start and end dates. All eligible stocks use those same dates.

## Calculations
Performance = 100 * stock close at t / stock close at start. Apply the same formula to the benchmark.

Relative Strength = 100 * (stock close at t / benchmark close at t) / (stock close at start / benchmark close at start). Use a horizontal benchmark reference at 100. Above 100 means cumulative outperformance since the common start date. This is a ratio, not the stock return minus benchmark return.

Use matching trading-session dates and positive finite closes. Require actual closes on the common start and end sessions. Do not forward-fill missing prices, shift individual baselines or fabricate earlier history. Internal missing sessions appear as gaps. Stocks without sufficient history remain visible in the symbol list as unavailable for the selected period. A shorter period may make them eligible.

## Chart presentation
User update: use the repo-bundled TradingView Lightweight Charts library to render the chart lines. Keep SVG only for collision-spaced symbol labels alongside the canvas. Preserve gaps with separate contiguous line runs, and dispose chart instances on redraw. Include TradingView attribution.

Give each stock a stable color across periods and views. Show symbol names and latest return at Performance endpoints; in Relative Strength show symbol names and the normalized RS value. Keep the benchmark bold and clearly labelled. Hover or click highlights a stock and dims others; show date, symbol and values in tooltips.

Prevent endpoint label collisions using vertically spaced labels with connector lines. Permit a taller chart and vertical scrolling as needed so every selected eligible symbol retains a readable label; do not silently hide labels or restrict stocks to a top-N subset.

## Comparison table
Below each panel, provide a sortable table containing symbol, stock return, benchmark return and their difference in percentage points for the selected period. All headers sort; missing values stay last. Keep every bucket member accessible, including unavailable members with explicit reasons. Table values describe price returns, not dividend-inclusive total returns.

## Data and integration
Reuse the existing near-52-week report parser and bucket definitions. Deduplicate stocks and exclude index/commodity anchor tokens from stock membership. Read prices via ohlc_db.load_ohlc_many and benchmark symbol NIFTY MIDSML 400. Preserve the existing candlestick dashboard; generate a separate comparison page at dashboard/near_52w_benchmark.html from a focused Python generator.

Build after the near-52-week report in the existing chart runner, with Python exit-code checks. Retain its existing publication behavior; no new scheduled task or separate fetcher. Show report date and price-data end date. Use the latest report, explicitly showing age; never imply a stale report is today's report. Validate the runner's existing behavior before implementing integration.

## Failure handling
If benchmark data or the report is invalid, fail generation without overwriting the previous output. Report unavailable stock data without failing healthy members. Explain empty buckets and periods with no eligible stocks. Write output atomically and include SEBI_HTML_BANNER and SEBI_HTML_FOOTER from disclaimer.py.

## Verification
Use small deterministic price fixtures to check both formulas, rebasing, calendar boundaries, matching dates, missing sessions, invalid prices, short IPO histories, anchor exclusion and deduplication. Verify report membership against rendered data and test that failures preserve previous output. Check sort, selection, period and view interactions in a browser, including crowded labels, scrolling and mobile layout. Run focused tests, PowerShell syntax validation for any edited runner and git diff --check.

## Boundaries
No new scanner filters, live data fetching, stock ranking gate, trading signals or historical cohort backtest. No changes to shared OHLC storage or existing candlestick behavior. Implementation follows review of this specification.

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
