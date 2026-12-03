"""Audit/backfill the latest near-52W cohort against real Kite benchmark sessions.

Dry run unless --apply is supplied. Never fills prelisting dates or invents prices.
Undo snapshots and source-unavailable exceptions stay in ignored logs/.
"""

import argparse
import json
import math
import sqlite3
import sys
import time
from datetime import datetime
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from near_52w_benchmark_dashboard import _report, BENCH_SYM
from ohlc_db import DB_PATH, load_ohlc_many


def find_gaps(frames, symbols, sessions):
    calendar = set(sessions)
    start, end = min(calendar), max(calendar)
    missing, extra = {}, {}
    for symbol in symbols:
        frame = frames.get(symbol)
        stored = set() if frame is None or frame.empty else set(pd.to_datetime(frame['date']).dt.strftime('%Y-%m-%d'))
        first = min(stored) if stored else start
        absent = sorted(d for d in calendar if d >= first and d not in stored)
        phantom = sorted(d for d in stored if start <= d <= end and d not in calendar)
        if absent:
            missing[symbol] = absent
        if phantom:
            extra[symbol] = phantom
    return missing, extra


def resolve_tokens(symbols, instruments):
    valid = {r['tradingsymbol']: int(r['instrument_token']) for r in instruments
             if (r.get('segment') == 'NSE' and r.get('instrument_type') == 'EQ')
             or (r.get('segment') == 'INDICES' and r.get('tradingsymbol') == BENCH_SYM)}
    result = {}
    for symbol in symbols:
        for candidate in [symbol, *(symbol + suffix for suffix in ['-BE', '-BZ', '-SM', '-ST'])]:
            if candidate in valid:
                result[symbol] = candidate, valid[candidate]
                break
    return result


def normalize_rows(symbol, raw):
    rows, seen = [], set()
    for candle in raw:
        day = str(candle['date'])[:10]
        pd.Timestamp(day)
        values = [float(candle[k]) for k in ['open', 'high', 'low', 'close']]
        if not all(math.isfinite(v) and v > 0 for v in values):
            raise ValueError(f'Invalid OHLC for {symbol} on {day}')
        op, hi, lo, close = values
        if hi < max(op, lo, close) or lo > min(op, hi, close) or day in seen:
            raise ValueError(f'Invalid range or duplicate date for {symbol} on {day}')
        volume = int(candle.get('volume', 0))
        if volume < 0:
            raise ValueError(f'Invalid volume for {symbol} on {day}')
        seen.add(day)
        rows.append((symbol, day, op, hi, lo, close, volume))
    return rows


def confirm_sessions(kite, benchmark_token, confirmation_token, benchmark_rows, candidates):
    """Recheck range omissions day-by-day, with a second index for closed dates."""
    restored = {row[1]: row for row in benchmark_rows}
    closed = []
    for day in candidates:
        rows = normalize_rows(BENCH_SYM, kite.historical_data(benchmark_token, day, day, 'day'))
        if any(row[1] != day for row in rows):
            raise ValueError('Unexpected date in benchmark confirmation')
        if rows:
            restored[day] = rows[0]
        else:
            time.sleep(.4)
            other = kite.historical_data(confirmation_token, day, day, 'day')
            if other:
                raise ValueError(f'Incomplete/conflicting index calendars on {day}; refusing deletions')
            closed.append(day)
        time.sleep(.4)
    return [restored[day] for day in sorted(restored)], closed


def apply_repairs(db_path, additions, removals, backup_path):
    """Insert missing candles only; archive exact rows before removing false sessions."""
    with sqlite3.connect(db_path, timeout=60) as con:
        con.execute('BEGIN IMMEDIATE')
        removed = []
        for symbol, day in removals:
            row = con.execute('SELECT symbol,date,open,high,low,close,volume FROM ohlc WHERE symbol=? AND date=?', (symbol, day)).fetchone()
            if row:
                removed.append(row)
        backup = Path(backup_path)
        backup.parent.mkdir(parents=True, exist_ok=True)
        pending = [r for r in additions if not con.execute('SELECT 1 FROM ohlc WHERE symbol=? AND date=?', r[:2]).fetchone()]
        with backup.open('x', encoding='utf-8') as fh:
            json.dump({'removed_rows': removed, 'insert_keys': [(r[0], r[1]) for r in pending]}, fh)
        before = con.total_changes
        con.executemany('DELETE FROM ohlc WHERE symbol=? AND date=?', removals)
        deleted = con.total_changes - before
        before = con.total_changes
        con.executemany('INSERT OR IGNORE INTO ohlc (symbol,date,open,high,low,close,volume) VALUES (?,?,?,?,?,?,?)', pending)
        inserted = con.total_changes - before
    return inserted, deleted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    sys.path.insert(0, str(ROOT / 'ema-compression-scanner'))
    from data_loader import get_kite, load_env
    from fetch_data import write_manifest
    report_date, members = _report((ROOT / 'near_52w_high_scans/near_52w_high_scans.md').read_text(encoding='utf-8'))
    kite = get_kite(load_env(ROOT / 'ema-compression-scanner/.env'))
    kite.timeout = 20
    instruments = kite.instruments('NSE')
    tokens = resolve_tokens([*members, BENCH_SYM], instruments)
    if BENCH_SYM not in tokens:
        raise ValueError('Benchmark instrument missing from live NSE instruments')
    start = (report_date - pd.DateOffset(years=1) - pd.Timedelta(days=8)).date().isoformat()
    end = report_date.date().isoformat()
    benchmark = normalize_rows(BENCH_SYM, kite.historical_data(tokens[BENCH_SYM][1], start, end, 'day'))
    sessions = sorted(r[1] for r in benchmark)
    if len(sessions) < 180 or sessions[-1] > end or (pd.Timestamp(sessions[0]) - pd.Timestamp(start)).days > 7 or (report_date - pd.Timestamp(sessions[-1])).days > 7:
        raise ValueError('Incomplete benchmark calendar; refusing database changes')
    frames = load_ohlc_many([*members, BENCH_SYM], lookback=800)
    missing, extra = find_gaps(frames, [*members, BENCH_SYM], sessions)
    candidates = sorted({day for days in extra.values() for day in days})
    confirmed_closed = []
    if candidates:
        secondary = [r for r in instruments if r.get('segment') == 'INDICES' and r.get('tradingsymbol') == 'NIFTY 50']
        if len(secondary) != 1:
            raise ValueError('Cannot independently confirm closed dates without NIFTY 50')
        benchmark, confirmed_closed = confirm_sessions(kite, tokens[BENCH_SYM][1], int(secondary[0]['instrument_token']), benchmark, candidates)
        sessions = [r[1] for r in benchmark]
        missing, extra = find_gaps(frames, [*members, BENCH_SYM], sessions)
        if any(day not in confirmed_closed for days in extra.values() for day in days):
            raise ValueError('Unconfirmed calendar omission; refusing deletions')
    print(f'Audit {sessions[0]} to {sessions[-1]}: {sum(map(len, missing.values()))} missing rows in {len(missing)} symbols; {sum(map(len, extra.values()))} non-session rows', flush=True)
    additions = [r for r in benchmark if r[1] in missing.get(BENCH_SYM, [])]
    unavailable, errors, aliases = {}, {}, {}
    for i, (symbol, days) in enumerate(missing.items(), 1):
        if symbol == BENCH_SYM:
            continue
        if symbol not in tokens:
            unavailable[symbol] = {'reason': 'No active instrument', 'dates': days}
            continue
        alias, token = tokens[symbol]
        if alias != symbol:
            aliases[symbol] = alias
        source = None
        for attempt in range(3):
            try:
                source = normalize_rows(symbol, kite.historical_data(token, min(days), max(days), 'day'))
                break
            except Exception as exc:
                if attempt == 2:
                    errors[symbol] = type(exc).__name__
                else:
                    time.sleep(1 + attempt)
        if source is not None:
            expected = set(days)
            found = {r[1] for r in source}
            additions.extend(r for r in source if r[1] in expected)
            absent = sorted(expected - found)
            if absent:
                unavailable[symbol] = {'reason': f'No historical candle from Kite ({alias})', 'dates': absent}
        if i % 10 == 0:
            print(f'Checked {i}/{len(missing)} symbols; {len(additions)} recoverable rows', flush=True)
        time.sleep(.4)
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    audit = {'report_date': end, 'missing_before': missing, 'false_sessions': extra, 'confirmed_closed_dates': confirmed_closed,
             'recoverable_rows': len(additions), 'aliases': aliases, 'source_unavailable': unavailable, 'errors': errors}
    if args.apply:
        removals = [(s, d) for s, dates in extra.items() for d in dates]
        backup = ROOT / 'logs' / f'near52_ohlc_undo_{stamp}.json'
        inserted, deleted = apply_repairs(DB_PATH, additions, removals, backup)
        with sqlite3.connect(DB_PATH) as con:
            write_manifest(con)
        after, phantom_after = find_gaps(load_ohlc_many([*members, BENCH_SYM], lookback=800), [*members, BENCH_SYM], sessions)
        audit.update(inserted=inserted, removed=deleted, remaining_gaps=after, remaining_false_sessions=phantom_after, backup=str(backup))
        print(f'Applied: inserted {inserted}; removed {deleted}; remaining gaps {sum(map(len, after.values()))}; false-session rows {sum(map(len, phantom_after.values()))}', flush=True)
    else:
        print(f'Dry run: {len(additions)} rows can be recovered. Use --apply to write.')
    destination = ROOT / 'logs' / f'near52_ohlc_repair_{stamp}.json'
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(f'Audit: {destination}', flush=True)
    if unavailable:
        print('Source-unavailable:', {s: len(d['dates']) for s, d in unavailable.items()}, flush=True)
    if errors:
        print('API errors:', errors, flush=True)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
