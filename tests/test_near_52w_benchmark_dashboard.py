import json
import sys
import shutil
import subprocess
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from near_52w_benchmark_dashboard import BENCH_SYM, build_payload, generate, build_html, load_cached_industries


REPORT = '''# NSE Near-52W-High Watchlist - 2026-12-02
```
###0-10%,NSE:NIFTYMIDSML400,NSE:NIFTYSMLCAP250,NSE:AAA,NSE:AAA,NSE:GAP,NSE:IPO,NSE:BAD,NSE:EQUAL,NSE:BELOW,###NEW LISTING,NSE:ABSENT
```
'''


def frame(values, dates=('2026-09-02', '2026-10-01', '2026-12-02')):
    return pd.DataFrame({'date': pd.to_datetime(dates), 'close': values})


def data():
    return {BENCH_SYM: frame([100, 105, 110]), 'AAA': frame([200, 210, 240]),
            'GAP': frame([100, None, 120]), 'IPO': frame([10, 12], ('2026-10-01', '2026-12-02')),
            'BAD': frame([0, 1, 2]), 'EQUAL': frame([100, 105, 110]), 'BELOW': frame([100, 100, 90])}


def test_normalization_and_full_membership():
    payload = build_payload(REPORT, data(), '2026-12-03')
    p = payload['periods']['3M']
    r = p['stocks']['AAA']
    assert p['start'] == '2026-09-02'
    assert r['performance'] == [100, 105, 120]
    assert r['relative'][-1] == pytest.approx(120 / 110 * 100)
    assert r['return'] == pytest.approx(20)
    assert r['difference'] == pytest.approx(10)
    assert payload['buckets']['0-10%'] == ['AAA', 'GAP', 'IPO', 'BAD', 'EQUAL', 'BELOW']
    assert 'ABSENT' in p['stocks']
    assert payload['report_age_days'] == 1
    json.dumps(payload, allow_nan=False)


def test_missing_prices_and_short_histories_are_not_filled():
    p = build_payload(REPORT, data(), '2026-12-03')['periods']['3M']
    assert p['stocks']['GAP']['performance'] == [100, None, 120]
    assert p['stocks']['GAP']['relative'][1] is None
    assert 'history' in p['stocks']['IPO']['reason'].lower()
    assert p['stocks']['BAD']['reason']
    assert p['stocks']['ABSENT']['reason']


def test_calendar_boundary_and_no_invented_long_history():
    result = build_payload(REPORT, data(), '2026-12-03')
    assert result['periods']['1M']['start'] == '2026-12-02'
    assert result['periods']['1Y']['reason']


@pytest.mark.parametrize('value', [None, 0, -1, float('inf')])
def test_invalid_benchmark_fails(value):
    prices = data()
    prices[BENCH_SYM] = frame([100, value, 110])
    with pytest.raises(ValueError, match='benchmark'):
        build_payload(REPORT, prices, '2026-12-03')


def test_no_shift_for_stale_stock_endpoint():
    prices = data()
    prices['AAA'] = frame([200, 210], ('2026-09-02', '2026-10-01'))
    r = build_payload(REPORT, prices, '2026-12-03')['periods']['3M']['stocks']['AAA']
    assert 'end' in r['reason']


def test_future_benchmark_sessions_excluded():
    prices = data()
    prices[BENCH_SYM] = pd.concat([prices[BENCH_SYM], frame([500], ('2026-12-03',))])
    assert build_payload(REPORT, prices, '2026-12-03')['end'] == '2026-12-02'


def test_generate_preserves_previous_output_on_failure(tmp_path):
    report = tmp_path / 'report.md'
    output = tmp_path / 'out.html'
    output.write_text('previous', encoding='utf-8')
    report.write_text(REPORT, encoding='utf-8')
    with pytest.raises(ValueError):
        generate(report, output, loader=lambda *a, **kw: {}, today='2026-12-03')
    assert output.read_text() == 'previous'
    report.write_text('invalid report')
    with pytest.raises(ValueError):
        generate(report, output, loader=lambda *a, **kw: data(), today='2026-12-03')
    assert output.read_text() == 'previous'


def test_html_uses_bundled_tradingview_and_generation_succeeds(tmp_path):
    report = tmp_path / 'report.md'
    output = tmp_path / 'out.html'
    report.write_text(REPORT, encoding='utf-8')
    payload = generate(report, output, loader=lambda *a, **kw: data(), today='2026-12-03')
    html = output.read_text(encoding='utf-8')
    assert 'SEBI registered' in html
    assert '<svg' in html or 'createElementNS' in html
    assert '<script src="vendor/lightweight-charts.js"></script>' in html
    assert 'LightweightCharts.createChart' in html
    assert 'addLineSeries' in html
    assert 'https://www.tradingview.com/' in html
    assert 'Select all' in html
    assert json.loads(html.split('<script id="chart-data" type="application/json">')[1].split('</script>')[0]) == payload


def test_html_escapes_script_terminators():
    html = build_html({'unsafe': '</script><script>alert(1)</script>'})
    assert '</script><script>alert(1)' not in html


def test_industry_groups_preserve_membership_and_fallback():
    industries = {'AAA': ' Software ', 'GAP': 'Software', 'IPO': 'Banks', 'BAD': '', 'EQUAL': None}
    payload = build_payload(REPORT, data(), '2026-12-03', industries=industries)
    assert payload['industry_groups']['Software'] == ['AAA', 'GAP']
    assert payload['industry_groups']['Banks'] == ['IPO']
    assert set(payload['industry_groups']['Unclassified']) == {'BAD', 'EQUAL', 'BELOW', 'ABSENT'}
    assert sorted(s for group in payload['industry_groups'].values() for s in group) == sorted(payload['periods']['3M']['stocks'])
    assert list(payload['industry_groups']) == ['Banks', 'Software', 'Unclassified']


def test_read_industry_cache_without_mutation(tmp_path):
    cache = tmp_path / 'industries.json'
    original = '{"as_of":"2026-12-02","industries":{"AAA":"Software","BAD":null}}'
    cache.write_text(original)
    assert load_cached_industries(cache) == {'AAA': 'Software'}
    assert cache.read_text() == original
    cache.write_text('invalid json')
    assert load_cached_industries(cache) == {}
    assert load_cached_industries(tmp_path / 'missing.json') == {}


def test_embedded_renderer_interactions(tmp_path):
    node = shutil.which('node')
    if not node:
        pytest.skip('Node is required for embedded renderer checks')
    output = tmp_path / 'fixture.html'
    output.write_text(build_html(build_payload(REPORT, data(), '2026-12-03')), encoding='utf-8')
    result = subprocess.run([node, str(Path(__file__).with_name('test_near_52w_benchmark_ui.cjs')), str(output)],
                            capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stdout + result.stderr
