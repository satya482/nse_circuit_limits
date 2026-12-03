from datetime import datetime
import sqlite3

import pandas as pd
import pytest

import fetch_data


@pytest.mark.parametrize('has_session', [False, True])
def test_delta_does_not_copy_quotes_onto_exchange_holidays(monkeypatch, has_session):
    con = sqlite3.connect(':memory:')
    fetch_data.init_db(con)
    today = fetch_data.date.today().isoformat()
    class Kite:
        quotes_requested = False
        def historical_data(self, token, start, end, interval):
            assert token == 1 and str(start) == today and str(end) == today
            return [{'date': datetime.fromisoformat(today), 'close': 100}] if has_session else []
        def quote(self, batch):
            self.quotes_requested = True
            return {'NSE:AAA': {'last_price': 11, 'ohlc': {'open': 10, 'high': 12, 'low': 9}, 'volume': 100}}
    kite = Kite()
    monkeypatch.setattr(fetch_data.time, 'sleep', lambda _: None)
    instruments = pd.DataFrame([{'tradingsymbol': fetch_data.BENCHMARK_SYM, 'instrument_token': 1}])
    fetch_data.delta_update(kite, instruments, ['AAA'], con)
    assert kite.quotes_requested == has_session
    assert con.execute('SELECT COUNT(*) FROM ohlc').fetchone()[0] == int(has_session)
