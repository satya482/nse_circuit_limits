"""Daily US near-52-week-high Markdown report and TradingView watchlists."""
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import os

import numpy as np
import pandas as pd

from disclaimer import SEBI_MD_HEADER, SEBI_MD_FOOTER
from us_daily_universe import get_universe, read_new_listings, resolve_manual_exchanges
from us_ohlc_db import load_ohlc_many
from us_near_52w_high_chart_dashboard import expected_us_session

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / 'us_near_52w_high_daily_scans'
BUCKETS = ('AT/NEW HIGH','0-10%','10-20%','20-30%','30-40%')


def tier_for(distance):
    if abs(distance) < .01:
        return BUCKETS[0]
    for boundary, label in zip((-10,-20,-30,-40), BUCKETS[1:]):
        if distance >= boundary:
            return label
    return None


def valid_history(raw, as_of):
    if raw is None or raw.empty:
        return None
    data = raw.copy()
    data['date'] = pd.to_datetime(data['date'])
    data = data.loc[data.date <= pd.Timestamp(as_of)].sort_values('date').drop_duplicates('date')
    if data.empty or data.date.iloc[-1] != pd.Timestamp(as_of):
        return None
    values = data[['open','high','low','close','volume']].apply(pd.to_numeric, errors='coerce')
    if (not np.isfinite(values.to_numpy()).all() or
            (values[['open','high','low','close']] <= 0).any().any() or
            (values.high < values[['open','low','close']].max(axis=1)).any() or
            (values.low > values[['open','high','close']].min(axis=1)).any() or
            (values.volume < 0).any()):
        return None
    data[values.columns] = values
    return data


def select_daily(ohlc_map, membership, manual_entries, as_of):
    rows, manual = [], []
    audit = {'stale_missing_or_invalid':0, 'short_history':0, 'outside_signal':0}
    manual_symbols = {entry.split(':')[-1] for entry in manual_entries}
    exchanges = {entry.split(':')[-1]:entry.split(':')[0]
                 for entry in manual_entries if ':' in entry}
    exchanges = {**membership, **exchanges}
    for symbol in sorted(set(membership) | manual_symbols):
        data = valid_history(ohlc_map.get(symbol), as_of)
        if data is None:
            audit['stale_missing_or_invalid'] += 1
            continue
        close = float(data.close.iloc[-1])
        high = float(data.high.tail(260).max())
        ema = float(data.close.ewm(span=200, adjust=False).mean().iloc[-1])
        distance = (close / high - 1)*100
        # Compare price directly so exact -40% boundaries survive floating-point rounding.
        qualifies = len(data) >= 260 and .6*high <= close <= high and close > ema
        row = dict(symbol=symbol, exchange=exchanges[symbol], close=close,
                   high_52w=high, ema200=ema, pct_from_high=distance,
                   tier=tier_for(round(distance, 10)), bars=len(data),
                   day_change=(close/data.close.iloc[-2]-1)*100 if len(data)>1 else None)
        if symbol in membership and qualifies:
            rows.append(row)
        elif symbol in manual_symbols:
            row['tier'] = 'NEW LISTINGS'
            manual.append(row)
        elif len(data)<260:
            audit['short_history'] += 1
        else:
            audit['outside_signal'] += 1
    rows.sort(key=lambda r:(BUCKETS.index(r['tier']), -r['pct_from_high'], r['symbol']))
    return rows, manual, audit


def render_report(rows, manual, as_of, audit):
    lines = [SEBI_MD_HEADER, '# US Daily Near-52-Week High Scanner', '',
        f'Price date: **{as_of}** (latest completed US session).', '',
        'NYSE/NASDAQ common stocks; price > $5; market cap >= $300M (no upper limit); '
        'average 10-day volume > 300K.', '',
        'Signal: at least 260 daily candles; close within 40% of rolling 260-day HIGH '
        'and strictly above daily EMA200. Prices are yfinance adjusted OHLC.', '',
        f'Qualified: {len(rows)} | Manual new listings: {len(manual)} | Audit: {audit}', '',
        '## Combined TradingView watchlist', '', '```text']
    for label in (*BUCKETS, 'NEW LISTINGS'):
        members = [r for r in rows+manual if r['tier']==label]
        if members:
            lines.append(f'###{label},'+','.join(f"{r['exchange']}:{r['symbol']}" for r in members))
    lines += ['```','']
    for label in (*BUCKETS, 'NEW LISTINGS'):
        members = [r for r in rows+manual if r['tier']==label]
        lines += [f'## {label}', '']
        if label == 'NEW LISTINGS':
            lines += ['Manual entries bypass universe and signal gates. High uses available history when shorter than 260 bars.', '']
        if not members:
            lines += ['No symbols.', '']
            continue
        lines += ['| Symbol | Close $ | % from high | 260-bar High $ | EMA200 $ | Day change % | Bars |',
                  '|---|---:|---:|---:|---:|---:|---:|']
        for r in members:
            change = 'N/A' if r['day_change'] is None else f"{r['day_change']:.2f}"
            lines.append(f"| {r['exchange']}:{r['symbol']} | {r['close']:.2f} | {r['pct_from_high']:.2f} | {r['high_52w']:.2f} | {r['ema200']:.2f} | {change} | {r['bars']} |")
        lines += ['', '```text', ','.join(f"{r['exchange']}:{r['symbol']}" for r in members), '```','']
    lines.append(SEBI_MD_FOOTER)
    return '\n'.join(lines).rstrip()+'\n'


def write_outputs(membership, ohlc_map, manual_entries, as_of, output_dir=OUTPUT_DIR):
    benchmark = ohlc_map.get('SPY')
    if benchmark is not None:
        benchmark = benchmark.loc[pd.to_datetime(benchmark.date) <= pd.Timestamp(as_of)]
        benchmark = benchmark.sort_values('date').tail(1)
    # SPY supplies the session date only; its historic prices are not a signal input.
    if valid_history(benchmark, as_of) is None:
        raise RuntimeError(f'SPY missing, invalid or stale for {as_of}; previous report preserved')
    rows, manual, audit = select_daily(ohlc_map, membership, manual_entries, as_of)
    if audit['stale_missing_or_invalid'] == len(set(membership) | {e.split(':')[-1] for e in manual_entries}):
        raise RuntimeError('All stock prices missing/invalid/stale; previous report preserved')
    report = render_report(rows, manual, as_of, audit)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    generated = datetime.now(ZoneInfo('Asia/Kolkata')).strftime('%Y-%m-%d')
    for name in (f'us_near_52w_high_daily_{generated}.md', 'us_near_52w_high_daily_latest.md'):
        target = output_dir/name
        temporary = target.with_suffix('.md.tmp')
        temporary.write_text(report, encoding='utf-8')
        os.replace(temporary, target)
    return rows, manual, audit


def main():
    membership = get_universe()
    entries = read_new_listings()
    metadata = resolve_manual_exchanges(entries, membership)
    entries = [f"{metadata[e.split(':')[-1]]}:{e.split(':')[-1]}" for e in entries]
    symbols = list(dict.fromkeys(['SPY', *membership, *(e.split(':')[-1] for e in entries)]))
    data = load_ohlc_many(symbols, lookback=10000)
    as_of = str(expected_us_session(pd.Timestamp.now(tz='Asia/Kolkata')).date())
    rows, manual, audit = write_outputs(membership, data, entries, as_of)
    print(f'US daily near-high: price date {as_of}; {len(rows)} qualified; {len(manual)} manual; {audit}')


if __name__ == '__main__':
    main()
