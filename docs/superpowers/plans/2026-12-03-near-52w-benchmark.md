> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.

# Near-52W Benchmark Implementation Plan

Execute inline using executing-plans and test-driven-development.

Goal: Build the approved bucketed Performance/RS dashboard from local report and OHLC data.
Architecture: A Python generator prepares every rolling period, embeds validated JSON in a standalone HTML template, and writes atomically. The existing vendored TradingView Lightweight Charts library renders interactive lines; SVG handles spaced symbol labels. Separate series preserve missing-data gaps.
Tech stack: Python, pandas, existing ohlc_db/report parser, TradingView Lightweight Charts v4.1.3, SVG labels, vanilla JavaScript.

## Constraints
Keep existing charts intact. Preserve unrelated worktree changes. Use disclaimer.py constants. Do not run the publishing runner or fetch prices during local verification.

## Task 1: Computation and failure safety
Files: near_52w_benchmark_dashboard.py, tests/test_near_52w_benchmark_dashboard.py.
Interfaces: build_payload(report_text, ohlc_map, today) -> dict; generate(report_path, output_path, loader, today) -> dict.
- [x] Write fixtures with a benchmark rising 10% and stock rising 20%; require Performance 120, RS 109.0909 and difference 10 percentage points.
- [x] Verify missing module failure using python -m pytest tests/test_near_52w_benchmark_dashboard.py -v.
- [x] Implement calendar DateOffset periods, common benchmark sessions, finite positive closes, endpoint requirements, internal null gaps, report date parsing, index anchor exclusion and unavailable reasons.
- [x] Test invalid report/benchmark preservation of existing output and JSON-safe serialization.
- [x] Re-run focused tests until passing.

## Task 2: Interactive standalone renderer
Files: templates/near_52w_benchmark.html, near_52w_benchmark_dashboard.py.
Consumes: payload with report_date, generated_date, end, buckets, periods and per-symbol results.
Produces: dashboard/near_52w_benchmark.html.
- [x] Build TradingView Lightweight Charts for all buckets; stable colors, highlighted stock, shared period/view selectors, tooltips, collision-spaced endpoint labels with connectors and vertical scrolling.
- [x] Add searchable symbol selections, Select all/Clear, sortable full-membership tables and explicit unavailable/empty messages.
- [x] Embed JSON safely and include SEBI_HTML_BANNER/SEBI_HTML_FOOTER.
- [x] Generate from local data with python near_52w_benchmark_dashboard.py.
- [x] Verify browser behavior with real data, narrow viewport, period/view switches, selection persistence, sorting and crowded labels.

Verification note: browser DOM automation was unavailable. Native Chrome inspection covered desktop controls; DOM-adapter regression checks covered all periods/views and narrow chart sizing. No mobile browser emulation was performed.

## Task 3: Workflow and handoff
Files: run_near_52w_high_chart_dashboard.ps1, HANDOFF.md.
- [x] Run the generator after existing chart generation; exit on failure and stage both HTML files in the runner's existing output commit.
- [x] Record generator path, formulas, data behavior and verification in HANDOFF.md.
- [x] Run new and existing chart tests, python compilation, powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools/check_ps1_syntax.ps1 and scoped git diff --check.
- [x] Review the final diff against the approved spec. Leave publication for explicit user instruction.

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
