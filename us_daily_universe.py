"""US daily near-high membership and manual watchlist shared with the fetcher."""
from pathlib import Path
import re

from tradingview_screener import Query, col

NEW_LISTINGS_PATH = Path(__file__).resolve().parent / 'us_new_listings.txt'


def read_new_listings(path=NEW_LISTINGS_PATH):
    if not Path(path).exists():
        return []
    result, seen = [], set()
    for line in Path(path).read_text(encoding='utf-8-sig').splitlines():
        token = line.split('#', 1)[0].strip().upper()
        if not token:
            continue
        if not re.fullmatch(r'(?:(?:NASDAQ|NYSE):)?[A-Z0-9][A-Z0-9.\-]*', token):
            raise ValueError(f'Invalid US watchlist entry: {token}')
        symbol = token.split(':')[-1]
        if symbol not in seen:
            seen.add(symbol)
            result.append(token)
    return result


def get_universe(page_size=1000):
    result, start = {}, 0
    while True:
        total, frame = (Query().set_markets('america').select('name', 'exchange')
            .where(col('exchange').isin(['NASDAQ','NYSE']),
                   col('type') == 'stock', col('typespecs').has(['common']),
                   col('close') > 5, col('market_cap_basic') >= 300_000_000,
                   col('average_volume_10d_calc') > 300_000)
            .order_by('name').offset(start).limit(start + page_size)
            .get_scanner_data(timeout=30))
        if frame.empty:
            raise RuntimeError('Empty/incomplete US daily universe; preserving report')
        before = len(result)
        result.update(zip(frame['name'], frame['exchange']))
        start += len(frame)
        if start >= total:
            break
        if len(result) == before:
            raise RuntimeError('US universe pagination made no progress')
    return result


def resolve_manual_exchanges(entries, membership):
    result = dict(membership)
    unresolved = []
    for entry in entries:
        if ':' in entry:
            exchange, symbol = entry.split(':')
            result[symbol] = exchange
        elif entry not in result:
            unresolved.append(entry)
    if unresolved:
        _, frame = (Query().set_markets('america').select('name','exchange')
            .where(col('exchange').isin(['NYSE','NASDAQ']), col('name').isin(unresolved))
            .limit(len(unresolved)*2).get_scanner_data(timeout=30))
        for name, group in frame.groupby('name'):
            exchanges = group['exchange'].unique()
            if len(exchanges) == 1:
                result[name] = exchanges[0]
        missing = set(unresolved) - result.keys()
        if missing:
            raise RuntimeError(f'Use exchange-prefixed manual symbols for: {sorted(missing)}')
    return result
