"""TradingView price-performance / relative-strength charts from local scanner data."""

import argparse
import json
import math
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

from disclaimer import SEBI_HTML_BANNER, SEBI_HTML_FOOTER
from near_52w_high_chart_dashboard import parse_near_52w_buckets
from near_52w_high_scanner import _PCT_BUCKETS_ORDER, NEW_LISTING_LABEL
from ohlc_db import load_ohlc_many
from union_chart_dashboard import BENCH_SYM, INDEX_ANCHORS, INDUSTRY_CACHE

ROOT = Path(__file__).resolve().parent
PERIODS = {'1M': 1, '3M': 3, '6M': 6, '1Y': 12}


def load_cached_industries(cache_path=INDUSTRY_CACHE):
    """Reuse the existing chart classification cache without network or writes."""
    try:
        payload = json.loads(Path(cache_path).read_text(encoding='utf-8'))
        cached = payload.get('industries', {}) if isinstance(payload, dict) else {}
        if not isinstance(cached, dict):
            return {}
        return {symbol.strip(): industry.strip() for symbol, industry in cached.items()
                if isinstance(symbol, str) and symbol.strip()
                and isinstance(industry, str) and industry.strip()}
    except (OSError, ValueError):
        return {}


def _report(text):
    match = re.search(r'^# NSE Near-52W-High Watchlist - (\d{4}-\d{2}-\d{2})\s*$', text, re.M)
    if not match:
        raise ValueError('Invalid near-52W report header')
    report_date = pd.Timestamp(match[1])
    members = {s: b for s, b in parse_near_52w_buckets(text).items()
               if s not in INDEX_ANCHORS and s != BENCH_SYM}
    if not members:
        raise ValueError('Invalid report: no stock members')
    return report_date, members


def _closes(frame):
    if frame is None or frame.empty or not {'date', 'close'}.issubset(frame.columns):
        return pd.Series(dtype=float)
    dates = pd.to_datetime(frame['date'], errors='coerce').dt.normalize()
    if dates.isna().any() or dates.duplicated().any():
        raise ValueError('Invalid or duplicate price dates')
    values = pd.to_numeric(frame['close'], errors='coerce').to_numpy()
    result = pd.Series(values, index=pd.DatetimeIndex(dates)).sort_index()
    return result.where(result.map(lambda v: pd.notna(v) and math.isfinite(v) and v > 0))


def build_payload(report_text, ohlc_map, today, industries=None):
    report_date, members = _report(report_text)
    generated = pd.Timestamp(today).normalize()
    if report_date > generated:
        raise ValueError('Report date is in the future')
    try:
        bench = _closes(ohlc_map.get(BENCH_SYM)).loc[:report_date]
    except ValueError as exc:
        raise ValueError(f'Invalid benchmark: {exc}') from exc
    if bench.empty or bench.isna().any():
        raise ValueError('Missing or invalid benchmark prices')
    end = bench.index[-1]
    buckets = {b: [s for s, bucket in members.items() if bucket == b]
               for b in [*_PCT_BUCKETS_ORDER, NEW_LISTING_LABEL]}
    industry_groups = {}
    for symbol in members:
        raw = (industries or {}).get(symbol)
        industry = raw.strip() if isinstance(raw, str) and raw.strip() else 'Unclassified'
        industry_groups.setdefault(industry, []).append(symbol)
    industry_groups = dict(sorted(industry_groups.items(), key=lambda item: (item[0] == 'Unclassified', item[0].casefold())))
    result = {'report_date': report_date.date().isoformat(), 'generated_date': generated.date().isoformat(),
              'report_age_days': (generated - report_date).days, 'end': end.date().isoformat(),
              'benchmark': BENCH_SYM, 'buckets': buckets, 'industry_groups': industry_groups, 'periods': {}}
    prices = {}
    for symbol in members:
        try:
            prices[symbol] = _closes(ohlc_map.get(symbol))
        except ValueError:
            prices[symbol] = pd.Series(dtype=float)
    for label, months in PERIODS.items():
        boundary = end - pd.DateOffset(months=months)
        selected = bench.loc[boundary:end]
        # Require evidence that stored benchmark history covers the requested window.
        if selected.empty or (bench.index[0] > boundary and (bench.index[0] - boundary).days > 7):
            result['periods'][label] = {'reason': 'Insufficient benchmark history for this period', 'stocks': {}}
            continue
        start = selected.index[0]
        normalized_bench = (selected / selected.iloc[0] * 100).tolist()
        bench_return = normalized_bench[-1] - 100
        period = {'start': start.date().isoformat(), 'end': end.date().isoformat(),
                  'dates': [d.date().isoformat() for d in selected.index],
                  'benchmark': normalized_bench, 'benchmark_return': bench_return, 'stocks': {}}
        for symbol, series in prices.items():
            if series.empty:
                record = {'reason': 'No valid price history available'}
            elif start not in series.index or pd.isna(series.loc[start]):
                record = {'reason': 'Insufficient history or invalid close on common start date'}
            elif end not in series.index or pd.isna(series.loc[end]):
                record = {'reason': 'Missing or invalid close on common end date'}
            else:
                aligned = series.reindex(selected.index)
                performance = aligned / aligned.iloc[0] * 100
                relative = performance / pd.Series(normalized_bench, index=selected.index) * 100
                safe = lambda values: [float(v) if pd.notna(v) and math.isfinite(v) else None for v in values]
                ret = float(performance.iloc[-1] - 100)
                record = {'performance': safe(performance), 'relative': safe(relative),
                          'return': ret, 'difference': ret - bench_return, 'reason': ''}
            period['stocks'][symbol] = record
        result['periods'][label] = period
    return result


def build_html(payload):
    template = (ROOT / 'templates' / 'near_52w_benchmark.html').read_text(encoding='utf-8')
    encoded = json.dumps(payload, allow_nan=False, separators=(',', ':')).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    return template.replace('@@BANNER@@', SEBI_HTML_BANNER).replace('@@FOOTER@@', SEBI_HTML_FOOTER).replace('@@DATA@@', encoded)


def generate(report_path, output_path, loader=load_ohlc_many, today=None):
    today = today or datetime.now(timezone(timedelta(hours=5, minutes=30))).date().isoformat()
    text = Path(report_path).read_text(encoding='utf-8')
    _, members = _report(text)
    prices = loader([*members, BENCH_SYM], lookback=800)
    payload = build_payload(text, prices, today, industries=load_cached_industries())
    html = build_html(payload)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + '.tmp')
    temporary.write_text(html, encoding='utf-8', newline='\n')
    temporary.replace(output)
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=ROOT / 'near_52w_high_scans' / 'near_52w_high_scans.md')
    parser.add_argument('--output', type=Path, default=ROOT / 'dashboard' / 'near_52w_benchmark.html')
    args = parser.parse_args()
    try:
        payload = generate(args.report, args.output)
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Benchmark dashboard generation failed: {exc}\n')
    count = sum(map(len, payload['buckets'].values()))
    print(f"Benchmark dashboard: {count} members; report {payload['report_date']}; prices through {payload['end']}; {args.output}")


if __name__ == '__main__':
    main()
