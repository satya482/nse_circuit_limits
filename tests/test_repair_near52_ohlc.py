import sqlite3
from pathlib import Path
import sys

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from repair_near52_ohlc import find_gaps, resolve_tokens, normalize_rows, apply_repairs, confirm_sessions


def test_gaps_exclude_prelisting_days_and_find_false_sessions():
    frames = {'IPO': pd.DataFrame({'date': pd.to_datetime(['2026-11-25', '2026-11-26'])}),
              'OLD': pd.DataFrame({'date': pd.to_datetime(['2026-11-23', '2026-11-24', '2026-11-27'])})}
    missing, extra = find_gaps(frames, ['IPO', 'OLD'], ['2026-11-23', '2026-11-25', '2026-11-27'])
    assert missing == {'IPO': ['2026-11-27'], 'OLD': ['2026-11-25']}
    assert extra == {'IPO': ['2026-11-26'], 'OLD': ['2026-11-24']}


def test_tokens_use_verified_series_alias_without_fuzzy_matching():
    instruments = [{'tradingsymbol': s, 'instrument_token': i, 'segment': 'NSE', 'instrument_type': 'EQ'}
                   for s, i in [('STLTECH-BE', 1), ('ABC', 2), ('ABCD', 3)]]
    assert resolve_tokens(['STLTECH', 'ABC', 'AB'], instruments) == {'STLTECH': ('STLTECH-BE', 1), 'ABC': ('ABC', 2)}


def test_invalid_candles_rejected():
    row = {'date': '2026-11-25', 'open': 10, 'high': 12, 'low': 9, 'close': 11, 'volume': 100}
    assert normalize_rows('AAA', [row]) == [('AAA', '2026-11-25', 10, 12, 9, 11, 100)]
    with pytest.raises(ValueError):
        normalize_rows('AAA', [{**row, 'close': float('nan')}])
    with pytest.raises(ValueError):
        normalize_rows('AAA', [{**row, 'high': 8}])


def test_repair_preserves_existing_prices_and_saves_removed_rows(tmp_path):
    db = tmp_path / 'market.db'
    with sqlite3.connect(db) as con:
        con.execute('CREATE TABLE ohlc (symbol,date,open,high,low,close,volume,PRIMARY KEY(symbol,date))')
        con.executemany('INSERT INTO ohlc VALUES (?,?,?,?,?,?,?)', [('AAA','2026-11-24',10,12,9,11,100),('AAA','2026-11-23',10,12,9,11,100)])
    rows = [('AAA','2026-11-25',10,13,9,12,100), ('AAA','2026-11-23',20,23,19,22,100)]
    backup = tmp_path / 'backup.json'
    assert apply_repairs(db, rows, [('AAA','2026-11-24')], backup) == (1, 1)
    assert '2026-11-24' in backup.read_text()
    with sqlite3.connect(db) as con:
        assert con.execute('SELECT date,close FROM ohlc ORDER BY date').fetchall() == [('2026-11-23',11),('2026-11-25',12)]


def test_partial_calendar_cannot_delete_a_real_session():
    candle = {'date': '2026-11-25', 'open': 100, 'high': 110, 'low': 90, 'close': 105, 'volume': 0}
    class Kite:
        def historical_data(self, token, start, end, interval):
            return [candle]
    # The range response omitted Nov 25. A narrow re-query restores the session.
    restored, closed = confirm_sessions(Kite(), 1, 2, [], ['2026-11-25'])
    assert restored[0][1] == '2026-11-25'
    assert closed == []
    frames = {'AAA': pd.DataFrame({'date': pd.to_datetime(['2026-11-25'])})}
    assert find_gaps(frames, ['AAA'], [r[1] for r in restored]) == ({}, {})


def test_conflicting_index_calendar_aborts_deletion():
    class Kite:
        def historical_data(self, token, start, end, interval):
            return [] if token == 1 else [{'date': start}]
    with pytest.raises(ValueError, match='conflicting'):
        confirm_sessions(Kite(), 1, 2, [], ['2026-11-25'])


def test_confirmed_holiday_requires_both_indices_empty():
    class Kite:
        def historical_data(self, token, start, end, interval):
            return []
    assert confirm_sessions(Kite(), 1, 2, [], ['2026-11-24']) == ([], ['2026-11-24'])
