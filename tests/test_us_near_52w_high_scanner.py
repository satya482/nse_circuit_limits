from pathlib import Path

import numpy as np
import pandas as pd
import pytest

import us_near_52w_high_scanner as scanner
import us_daily_universe as universe


def history(n=280, last=95):
    close = np.linspace(30, last, n)
    return pd.DataFrame(dict(date=pd.bdate_range('2025-01-01', periods=n),
                             open=close, high=100., low=close-1,
                             close=close, volume=500000))


@pytest.mark.parametrize('last,tier', [(100,'AT/NEW HIGH'), (90,'0-10%'),
    (80,'10-20%'), (70,'20-30%'), (60,'30-40%'), (59.9,None)])
def test_daily_boundaries(last, tier):
    data = history(last=last)
    rows, manual, audit = scanner.select_daily({'ABC':data}, {'ABC':'NASDAQ'}, [], data.date.iloc[-1])
    assert (rows[0]['tier'] if rows else None) == tier


def test_short_stale_flat_and_rolling_high():
    data = history()
    data.loc[0,'high'] = 1000
    flat = data.assign(close=95.)
    rows, _, audit = scanner.select_daily(
        {'GOOD':data, 'FLAT':flat, 'SHORT':data.tail(259), 'STALE':data.iloc[:-1]},
        dict.fromkeys(['GOOD','FLAT','SHORT','STALE'],'NYSE'), [], data.date.iloc[-1])
    assert [r['symbol'] for r in rows] == ['GOOD']
    assert rows[0]['high_52w'] == 100
    assert audit['stale_missing_or_invalid'] == 1


def test_manual_bypass_dedupe_and_report():
    data = history()
    short = data.tail(2).assign(open=10., close=10., low=9.)
    rows, manual, _ = scanner.select_daily({'ABC':data,'IPO':short},
        {'ABC':'NASDAQ'}, ['NASDAQ:ABC','NYSE:IPO','NASDAQ:MISSING'], data.date.iloc[-1])
    assert [r['symbol'] for r in manual] == ['IPO']
    report = scanner.render_report(rows, manual, str(data.date.iloc[-1].date()), {})
    assert 'NASDAQ:ABC' in report and 'NYSE:IPO' in report
    assert 'SEBI registered' in report and 'NSE:' not in report
    assert 'NEW LISTINGS' in report


def test_manual_parser(tmp_path):
    path = tmp_path/'list.txt'
    path.write_text('# comments\nnasdaq:aapl\nAAPL\nnyse:brk.b\n', encoding='utf-8')
    assert universe.read_new_listings(path) == ['NASDAQ:AAPL','NYSE:BRK.B']


def test_preserve_report_on_stale_benchmark(tmp_path):
    path = tmp_path/'us_near_52w_high_daily_latest.md'
    path.write_text('previous SEBI registered report')
    with pytest.raises(RuntimeError, match='SPY'):
        scanner.write_outputs({'ABC':'NASDAQ'}, {'SPY':history(), 'ABC':history()}, [],
                              '2030-01-01', output_dir=tmp_path)
    assert path.read_text() == 'previous SEBI registered report'


def test_report_write_and_all_missing_preserves_previous(tmp_path):
    data = history()
    as_of = str(data.date.iloc[-1].date())
    rows, _, _ = scanner.write_outputs({'ABC':'NASDAQ'}, {'ABC':data,'SPY':data},
                                       [], as_of, output_dir=tmp_path)
    path = tmp_path/'us_near_52w_high_daily_latest.md'
    previous = path.read_text(encoding='utf-8')
    assert len(rows) == 1 and 'NASDAQ:ABC' in previous
    assert previous.endswith('\n') and not previous.endswith('\n\n')
    with pytest.raises(RuntimeError, match='All stock'):
        scanner.write_outputs({'ABC':'NASDAQ'}, {'SPY':data}, [], as_of, output_dir=tmp_path)
    assert path.read_text(encoding='utf-8') == previous


def test_benchmark_checks_reference_session_only(tmp_path):
    data = history()
    benchmark = data.copy()
    benchmark.loc[0,'open'] = 1000  # unrelated historic anomaly; SPY is a date reference
    rows, _, _ = scanner.write_outputs({'ABC':'NASDAQ'}, {'ABC':data,'SPY':benchmark},
        [], str(data.date.iloc[-1].date()), output_dir=tmp_path)
    assert len(rows) == 1


def test_filters_unfinished_session_and_invalid_prices():
    data = history()
    as_of = data.date.iloc[-2]
    data.loc[data.index[-1], 'high'] = 10000
    invalid = data.copy()
    invalid.loc[5,'close'] = float('nan')
    rows, _, audit = scanner.select_daily({'GOOD':data,'BAD':invalid},
        {'GOOD':'NYSE','BAD':'NASDAQ'}, [], as_of)
    assert rows[0]['high_52w'] == 100
    assert audit['stale_missing_or_invalid'] == 1


def test_paginated_universe(monkeypatch):
    class FakeQuery:
        def __init__(self): self.start=0
        def __getattr__(self, name): return lambda *a, **kw: self
        def offset(self, start): self.start=start; return self
        def get_scanner_data(self, **kw):
            names = ['AAA','BBB'] if self.start == 0 else ['CCC']
            return 3, pd.DataFrame({'name':names,'exchange':['NASDAQ']*len(names)})
    monkeypatch.setattr(universe, 'Query', FakeQuery)
    assert list(universe.get_universe(page_size=2)) == ['AAA','BBB','CCC']


def test_daily_runner_integration():
    root = Path(__file__).resolve().parents[1]
    orchestrator = (root/'run_all_scanners.ps1').read_text(encoding='utf-8')
    assert 'Run-Scanner "US_Near52WDaily"' in orchestrator
    runner = (root/'run_us_near_52w_high_scanner.ps1').read_text(encoding='utf-8')
    assert 'us_near_52w_high_scanner.py' in runner
    assert '--no-verify --only' in runner


@pytest.mark.parametrize('symbols', [['BRK.B'], ['BRK.B','AAPL']])
def test_fetch_maps_share_classes_and_handles_single_multiindex(monkeypatch, symbols):
    import fetch_us_data as fetch
    downloaded = []
    def download(tickers, **kwargs):
        requested = [tickers] if isinstance(tickers, str) else tickers
        downloaded.extend(requested)
        values = pd.DataFrame({'Open':[10.], 'High':[12.], 'Low':[9.],
                               'Close':[11.], 'Volume':[1000]},
                              index=pd.to_datetime(['2026-12-03']))
        return pd.concat({s:values for s in requested}, axis=1)
    monkeypatch.setattr(fetch.yf, 'download', download)
    result = fetch._download_batch(symbols, '2y')
    assert downloaded == [s.replace('.','-') for s in symbols]
    assert set(result) == set(symbols)
    assert result['BRK.B'].close.iloc[0] == 11
