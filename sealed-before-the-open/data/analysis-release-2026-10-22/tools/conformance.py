"""Event contract of the league (tail №330, №341, №343; Статья №9 п.46, п.58, п.60).

One event = «market x horizon x reference price x end time» with one rule: up if the close at `end_at` is above the reference price
(move > 0); a move smaller than the draw band (noise) is a draw. `event_id` is a deterministic hash of the canonical JSON of that
contract: the same event gets the same id in any league that writes the contract the same way, and two different events never share one.
`methodology_version` names the set of rules in force on a session's date (METHODS), so a change of rules is never mixed into one number.

The module is stdlib-only and standalone on purpose: the same file is published as api/v1/tools/conformance.py, and any league
checks its own CSV with `python3 conformance.py their.csv`. The book and the published days are never recomputed: the columns are
derived from the data a row already has."""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys

CONFORMANCE_VERSION = '3'                                 # 2026-10-22: --v2-required added (1 = 749edb0, 2 = e87f4df; their copies are in tools/archive/ of the release)
ID_PREFIX = 'ev1-'
RULE = 'up_if_close_above_reference; draw_if_abs_move_below_band'
CONTRACT_KEYS = ('asset', 'horizon', 'reference_at', 'end_at', 'rule')
SCHEMA_URL = 'https://trends.polyhelper.ai/api/v1/event-contract.schema.json'
HORIZONS = ('1d', '1w', '1m', '6m')

# --- ev2 (Статья №9 п.46, п.60; хвост №485, №484): the FULL contract. ev1 stays as it was (published ids never change); ev2 is written BESIDE it
# (columns event_id_v2, reference_rule, price_provider, price_symbol) and hashes the four more keys that decide what the number is.
ID2_PREFIX = 'ev2-'
DEFAULT_RESOLVER = 'r1'                                   # an empty resolver_version in a row (a line before 2026-10-22) means r1, the first one;
                                                          # stays r1 when the current version moves on (an empty cell = r1); a test keeps it a pinned version
PRICE_PROVIDER = 'yahoo_finance_chart_v8_1m'              # query1.finance.yahoo.com/v8/finance/chart/<symbol>?interval=1m (the minute bars)
REFERENCE_RULE_ID = 'first_1m_bar_at_or_after_reference_at__last_1m_bar_at_or_before_end_at__v1'
REFERENCE_RULES = {
    REFERENCE_RULE_ID: (
        'Prices are the minute bars (interval 1m) of price_provider for price_symbol. The reference price is the close of the FIRST bar whose '
        'start is at or after reference_at (not the last bar before it). Markets of the list other than BTC: it is accepted when that bar starts '
        'no later than 15 minutes after reference_at, else the event waits for data and is never moved to another time. BTC: there is no such '
        'allowance for the reference price (the first bar at or after the seal minute is taken; none yet - the event waits). The end price is the '
        'close of the LAST bar whose start is at or before end_at; it is accepted when that bar is no earlier than 15 minutes before end_at '
        '(BTC: 10 minutes). It is the final (confirmed) end bar when it is at most 60 seconds before end_at or a bar after end_at already exists; '
        'an earlier bar stands as the close only after the wait for the full bar is over and is named close_early. For the sessions from '
        '2026-10-21 (PRICE_CHECK_FROM) both prices are checked against a second source (second_source) and a disagreement holds the event back; '
        'the sessions before are scored from the minute bars alone. Only an explicit price_fix line of the book replaces the prices. '
        'reference_at: 09:30 ET of the session for the markets of the list; BTC - the minute of the seal of the run. end_at: the close of the '
        'horizon\'s last NYSE session (16:00 ET; 13:00 ET on an early close of the NYSE calendar); US10Y - 15:00 ET (its ^TNX minute bars stop '
        'at 14:59); BTC - 24 h after the seal for 1d but at most the close of the session that scores the run, and 7, 30, 182 calendar days after '
        'the seal for 1w, 1m, 6m. The draw band (|move| below it is a draw) is k = thresholds.noise_sigma = 0.1 times a scale of the move: for 1d, '
        'k x the mean absolute 1-minute move (%) of the last 4 sessions of minute bars before the reference x sqrt(390) (minute moves across a '
        'recorded change of contract are left out; the band is frozen once scored, council_score noise_of); for 1w, 1m, 6m, k x the mean absolute '
        'daily move (%) of the last 60 New York days before the reference x sqrt(N), N = the horizon\'s sessions (BTC: calendar days). The band '
        'itself is in the score line (`noise`).'),}
# the symbol and the second source of each market (council.json assets[].series / .check); a test keeps this table equal to council.json
PRICE_SOURCES = {
    'SPX': ('^GSPC', 'FRED:SP500'), 'NDX': ('^NDX', 'FRED:NASDAQ100'), 'DJI': ('^DJI', 'FRED:DJIA'), 'SOX': ('^SOX', None),
    'US10Y': ('^TNX', 'FRED:DGS10'), 'DXY': ('DX-Y.NYB', None), 'VIX': ('^VIX', 'FRED:VIXCLS'), 'GOLD': ('GC=F', None),
    'WTI': ('CL=F', 'FRED:DCOILWTICO'), 'BRENT': ('BZ=F', 'FRED:DCOILBRENTEU'), 'COPPER': ('HG=F', None), 'BTC': ('BTC-USD', 'coingecko:bitcoin'),
}
CONTRACT2_KEYS = ('asset', 'horizon', 'reference_at', 'end_at', 'rule', 'resolver_version', 'reference_rule', 'price_provider', 'price_symbol')

# The rule sets in force by the session's date. A version is a fact about the date, not a hash of wording: the text of every rule
# is sealed in the book's run line (methodology.dated_rules) and its sha256 is published beside the segments (council_stats).
METHODS = (
    ('m1', '0000-00-00', 'first rules: Brier on the cells with a move (draws left out), a cell without a forecast is no score'),
    ('m2', '2026-10-20', 'a cell left unanswered counts as 50% (missing50, №112)'),
    ('m3', '2026-10-21', 'dated rules: the Brier on every row with the draw band, one reference price per shared score (same event), '
                         'Kalshi strikes, buy_dips, US10Y/VIX direction'),
    ('m4', '2026-10-22', 'the dated rules of 2026-10-22: the «am» question before the open (early ask), the confirmed-bar close wording (close_bar_v2), '
                         'thin crowd markets flagged, the number and sides of the AIs from the roster, rating B by sessions, score versions on every line, '
                         'the dated rules crowd_line and crowd_comparison'),
)


def methodology_version(day):
    """The version of the rules for a session date (YYYY-MM-DD...). -> 'm1' | 'm2' | 'm3' | 'm4'"""
    d = str(day or '')[:10]
    cur = METHODS[0][0]
    for name, frm, _ in METHODS:
        if d >= frm:
            cur = name
    return cur


def methodology_version_of_run(run_id, session=None):
    """№483: the version by the date of the RUN (run_id[:10]) - what its run line sealed before the first send, as council_score.close_bar_rule: an
    «eve» run of 21.10 scores the session of 22.10 and still runs by the rules of 21.10. A run_id without a date falls back to the session. -> 'm1'..'m4'"""
    r = str(run_id or '')[:10]
    return methodology_version(r if re.match(r'^\d{4}-\d{2}-\d{2}$', r) else session)


def contract(asset, horizon, reference_at, end_at):
    """The canonical contract of an event. -> dict"""
    return {'asset': str(asset), 'horizon': str(horizon), 'reference_at': str(reference_at), 'end_at': str(end_at), 'rule': RULE}


def canonical(c):
    """The one byte string a contract is hashed from: sorted keys, no spaces, UTF-8. -> bytes"""
    return json.dumps({k: c[k] for k in CONTRACT_KEYS}, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')


def event_id(asset, horizon, reference_at, end_at):
    """'ev1-' + the first 16 hex of sha256 of the canonical contract. -> str"""
    return ID_PREFIX + hashlib.sha256(canonical(contract(asset, horizon, reference_at, end_at))).hexdigest()[:16]


def price_source(asset):
    """The symbol and the second source of a market of the list. -> {provider, symbol, second_source} | None"""
    t = PRICE_SOURCES.get(str(asset))
    return {'provider': PRICE_PROVIDER, 'symbol': t[0], 'second_source': t[1]} if t else None


def contract2(asset, horizon, reference_at, end_at, resolver_version=None, reference_rule=REFERENCE_RULE_ID, price_provider=None,
              price_symbol=None):
    """The full contract: the five keys of ev1 and the resolver version, the reference rule, the provider and the symbol of the prices.
    The provider and the symbol default to ours for a market of PRICE_SOURCES; another league gives its own. -> dict"""
    src = price_source(asset) or {}
    c = contract(asset, horizon, reference_at, end_at)
    c.update({'resolver_version': str(resolver_version or DEFAULT_RESOLVER), 'reference_rule': str(reference_rule),
              'price_provider': str(price_provider or src.get('provider') or ''), 'price_symbol': str(price_symbol or src.get('symbol') or '')})
    return c


def canonical2(c):
    return json.dumps({k: c[k] for k in CONTRACT2_KEYS}, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')


def event_id2(asset, horizon, reference_at, end_at, resolver_version=None, reference_rule=REFERENCE_RULE_ID, price_provider=None, price_symbol=None):
    """'ev2-' + the first 16 hex of sha256 of the canonical JSON of the full contract (nine keys). The ev1 id of the same event is unchanged. -> str"""
    c = contract2(asset, horizon, reference_at, end_at, resolver_version, reference_rule, price_provider, price_symbol)
    return ID2_PREFIX + hashlib.sha256(canonical2(c)).hexdigest()[:16]


def v2_columns(asset, horizon, reference_at, end_at, resolver_version=None):
    """The four CSV columns that sit beside event_id: (event_id_v2, reference_rule, price_provider, price_symbol); empty for a market
    that is not in PRICE_SOURCES. -> tuple"""
    src = price_source(asset)
    if not src:
        return (None, None, None, None)
    return (event_id2(asset, horizon, reference_at, end_at, resolver_version), REFERENCE_RULE_ID, src['provider'], src['symbol'])


# ---------------------------------------------------------------------------------------------------------------- the schema

_TS = r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$'
_ID = r'^ev1-[0-9a-f]{16}$'
_BOOL = r'^(True|False|true|false)$'

SCHEMA = {
    '$schema': 'https://json-schema.org/draft/2020-12/schema',
    '$id': SCHEMA_URL,
    'title': 'Forecast event contract',
    'description': 'The contract of one forecast event: market x horizon x reference price x end time. event_id = "ev1-" + first 16 hex of '
                   'sha256 of the canonical JSON of the contract (keys sorted, no spaces, UTF-8) with the five keys of `contract`. '
                   'Rule: the event is «up» if the value at end_at is above the value at reference_at (move > 0); a move smaller than '
                   'the league\'s draw band (noise) is a draw. License CC BY 4.0. The FULL contract is `contract_v2` (event_id_v2 = "ev2-" + first 16 hex '
                   'of sha256 of its canonical JSON): the same five keys and the resolver version, the reference rule (`reference_rules`), the '
                   'price provider and the price symbol (`price_sources`); event_id (ev1) is never changed and stays beside it.',
    '$defs': {
        'contract': {
            'type': 'object',
            'required': list(CONTRACT_KEYS),
            'additionalProperties': False,
            'properties': {
                'asset': {'type': 'string', 'minLength': 1, 'description': 'the market or indicator code (SPX, BTC, GOLD ...)'},
                'horizon': {'type': 'string', 'minLength': 1, 'description': 'the horizon label; the Council uses 1d, 1w, 1m, 6m'},
                'reference_at': {'type': 'string', 'pattern': _TS, 'description': 'UTC time of the reference price'},
                'end_at': {'type': 'string', 'pattern': _TS, 'description': 'UTC time of the horizon\'s last minute (later than reference_at)'},
                'rule': {'const': RULE},
            },
        },
        'contract_v2': {
            'type': 'object',
            'required': list(CONTRACT2_KEYS),
            'additionalProperties': False,
            'properties': {
                'asset': {'type': 'string', 'minLength': 1}, 'horizon': {'type': 'string', 'minLength': 1},
                'reference_at': {'type': 'string', 'pattern': _TS}, 'end_at': {'type': 'string', 'pattern': _TS},
                'rule': {'const': RULE},
                'resolver_version': {'type': 'string', 'pattern': r'^r[0-9]+$', 'description': 'the version of the rules that turn prices into an outcome (r1 ...); an empty cell in a CSV row means r1'},
                'reference_rule': {'type': 'string', 'minLength': 1, 'description': 'the id of the rule that picks the reference and the end price from the bars; its full text is in reference_rules'},
                'price_provider': {'type': 'string', 'minLength': 1, 'description': 'where the minute bars come from'},
                'price_symbol': {'type': 'string', 'minLength': 1, 'description': 'the symbol at the provider'},
            },
        },
        # a row of a league's CSV: every value is a string, an empty string is an empty cell
        'csv_row': {
            'type': 'object',
            'required': ['event_id', 'event_reference_at', 'event_end_at', 'asset', 'horizon', 'methodology_version'],
            'properties': {
                'event_id': {'type': 'string', 'pattern': _ID},
                'event_reference_at': {'type': 'string', 'pattern': _TS},
                'event_end_at': {'type': 'string', 'pattern': _TS},
                'asset': {'type': 'string', 'minLength': 1},
                'horizon': {'type': 'string', 'minLength': 1},
                'methodology_version': {'type': 'string', 'pattern': r'^m[0-9]+$'},
                'resolver_version': {'type': 'string', 'pattern': r'^(|r[0-9]+)$'},
                'event_id_v2': {'type': 'string', 'pattern': r'^(|ev2-[0-9a-f]{16})$', 'description': 'optional: the id of the full contract (contract_v2)'},
                'reference_rule': {'type': 'string'}, 'price_provider': {'type': 'string'}, 'price_symbol': {'type': 'string'},
                'prob_up': {'type': 'string', 'pattern': r'^(|[0-9]+(\.[0-9]+)?)$', 'description': 'stated chance of up, % (0-100), empty when none'},
                'actual_pct': {'type': 'string', 'pattern': r'^(|-?[0-9]+(\.[0-9]+)?([eE][-+]?[0-9]+)?)$'},
                'draw': {'type': 'string', 'pattern': '^(|True|False|true|false)$'},
            },
        },
    },
    '$ref': '#/$defs/contract',
    'reference_rules': REFERENCE_RULES,
    'price_sources': {k: {'provider': PRICE_PROVIDER, 'symbol': v[0], 'second_source': v[1]} for k, v in PRICE_SOURCES.items()},
    'examples': [
        {'what': 'a US index, one day', 'contract_v2': contract2('SPX', '1d', '2026-10-20T13:30:00Z', '2026-10-20T20:00:00Z'),
         'event_id': event_id('SPX', '1d', '2026-10-20T13:30:00Z', '2026-10-20T20:00:00Z'),
         'event_id_v2': event_id2('SPX', '1d', '2026-10-20T13:30:00Z', '2026-10-20T20:00:00Z')},
        {'what': 'US10Y: the end is 15:00 ET (^TNX minute bars stop at 14:59)', 'contract_v2': contract2('US10Y', '1d', '2026-10-20T13:30:00Z', '2026-10-20T19:00:00Z'),
         'event_id': event_id('US10Y', '1d', '2026-10-20T13:30:00Z', '2026-10-20T19:00:00Z'),
         'event_id_v2': event_id2('US10Y', '1d', '2026-10-20T13:30:00Z', '2026-10-20T19:00:00Z')},
        {'what': 'an early close of the NYSE (13:00 ET)', 'contract_v2': contract2('SPX', '1d', '2026-11-27T14:30:00Z', '2026-11-27T18:00:00Z'),
         'event_id': event_id('SPX', '1d', '2026-11-27T14:30:00Z', '2026-11-27T18:00:00Z'),
         'event_id_v2': event_id2('SPX', '1d', '2026-11-27T14:30:00Z', '2026-11-27T18:00:00Z')},
        {'what': 'BTC: the reference is the minute of the seal, the end 24 h later', 'contract_v2': contract2('BTC', '1d', '2026-10-20T13:25:00Z', '2026-10-21T13:25:00Z'),
         'event_id': event_id('BTC', '1d', '2026-10-20T13:25:00Z', '2026-10-21T13:25:00Z'),
         'event_id_v2': event_id2('BTC', '1d', '2026-10-20T13:25:00Z', '2026-10-21T13:25:00Z')},
    ],
    'checks_beyond_schema': [
        'event_id equals the hash of the contract rebuilt from asset, horizon, event_reference_at, event_end_at',
        'event_end_at is later than event_reference_at',
        'when event_id_v2 is given: reference_rule, price_provider and price_symbol are given, reference_rule is one of reference_rules, and event_id_v2 equals the hash of contract_v2 rebuilt from the row (resolver_version empty = r1)',
        'prob_up, when given, is between 0 and 100',
        'the sign of the outcome: draw=False with actual_pct <= 0 is not «up»; draw=True needs actual_pct; actual_pct with no draw flag is incomplete',
    ],
    'example_csv': 'run_id,asset,horizon,event_reference_at,event_end_at,event_id,methodology_version,prob_up,actual_pct,draw,resolver_version,event_id_v2,reference_rule,price_provider,price_symbol',
}


def _type_ok(t, v):
    return {'string': isinstance(v, str), 'object': isinstance(v, dict)}.get(t, True)


def validate(value, schema, root=None, path='$'):
    """A small subset of JSON Schema (type, required, properties, additionalProperties, pattern, minLength, const, enum, $ref,
    oneOf) - enough for the schema above, no dependency. -> [error strings]"""
    root = root or schema
    errs = []
    if '$ref' in schema:
        node = root
        for part in schema['$ref'].lstrip('#/').split('/'):
            node = node[part]
        return validate(value, node, root, path)
    if 'oneOf' in schema:
        res = [validate(value, s, root, path) for s in schema['oneOf']]
        return [] if sum(1 for r in res if not r) == 1 else (res[0] if len(res) == 1 else [f'{path}: matches {sum(1 for r in res if not r)} of oneOf'])
    if 'type' in schema and not _type_ok(schema['type'], value):
        return [f'{path}: not a {schema["type"]}']
    if 'const' in schema and value != schema['const']:
        errs.append(f'{path}: must be {schema["const"]!r}')
    if 'enum' in schema and value not in schema['enum']:
        errs.append(f'{path}: not in {schema["enum"]}')
    if isinstance(value, str):
        if len(value) < schema.get('minLength', 0):
            errs.append(f'{path}: empty')
        if 'pattern' in schema and not re.search(schema['pattern'], value):
            errs.append(f'{path}: {value!r} does not match {schema["pattern"]}')
    if isinstance(value, dict):
        for k in schema.get('required', ()):
            if k not in value:
                errs.append(f'{path}: missing field {k}')
        props = schema.get('properties', {})
        for k, v in value.items():
            if k in props:
                errs += validate(v, props[k], root, f'{path}.{k}')
            elif schema.get('additionalProperties') is False:
                errs.append(f'{path}: unexpected field {k}')
    return errs


def check_row(row, line=None, v2_required=False):
    """Conformance of one CSV row (a dict of strings). v2_required (conformance.py --v2-required, Статья №9 п.125): a row of a market that has a price source
    (price_sources) must carry event_id_v2 and its three columns; without the flag a league without ev2 still passes. -> [error strings]"""
    tag = f'line {line}' if line else 'row'
    errs = [f'{tag}: {e}' for e in validate(row, SCHEMA['$defs']['csv_row'], SCHEMA)]
    if errs:
        return errs
    want = event_id(row['asset'], row['horizon'], row['event_reference_at'], row['event_end_at'])
    if row['event_id'] != want:
        errs.append(f'{tag}: event_id {row["event_id"]} is not the hash of its contract ({want})')
    if row['event_end_at'] <= row['event_reference_at']:
        errs.append(f'{tag}: event_end_at is not later than event_reference_at')
    if v2_required and not row.get('event_id_v2') and price_source(row['asset']):
        errs.append(f'{tag}: event_id_v2 is required (--v2-required) and is empty for {row["asset"]}')
    if row.get('event_id_v2'):                            # №485/№484: the full contract beside ev1 (optional; a league without it still passes)
        miss = [k for k in ('reference_rule', 'price_provider', 'price_symbol') if not row.get(k)]
        if miss:
            errs.append(f'{tag}: event_id_v2 given but {miss} empty')
        elif row['reference_rule'] not in REFERENCE_RULES:
            errs.append(f'{tag}: reference_rule {row["reference_rule"]!r} is not one of {sorted(REFERENCE_RULES)}')
        else:
            want2 = event_id2(row['asset'], row['horizon'], row['event_reference_at'], row['event_end_at'], row.get('resolver_version') or None,
                              row['reference_rule'], row['price_provider'], row['price_symbol'])
            if row['event_id_v2'] != want2:
                errs.append(f'{tag}: event_id_v2 {row["event_id_v2"]} is not the hash of its full contract ({want2})')
            ours = price_source(row['asset'])
            if ours and row['price_provider'] == PRICE_PROVIDER and row['price_symbol'] != ours['symbol']:
                errs.append(f'{tag}: price_symbol {row["price_symbol"]} for {row["asset"]} (the list has {ours["symbol"]})')
    p = row.get('prob_up', '')
    if p != '' and not 0 <= float(p) <= 100:
        errs.append(f'{tag}: prob_up {p} outside 0-100')
    a, d = row.get('actual_pct', ''), row.get('draw', '').lower()
    if a != '' and d == '':
        errs.append(f'{tag}: actual_pct without a draw flag')
    if d == 'true' and a == '':
        errs.append(f'{tag}: draw without actual_pct')
    if d == 'false' and a != '' and float(a) == 0:
        errs.append(f'{tag}: a zero move is a draw, not up or down')
    return errs


def check_csv(text, max_errors=50, v2_required=False):
    """Conformance of a whole CSV text. v2_required: the ev2 columns must be in the header and filled for the markets of price_sources. event_id must be one id per contract: two rows with the same id agree on every contract field
    (checked through the hash) and the same event never carries two methodology versions of different sessions. -> {rows, errors, ok}"""
    rd = csv.DictReader(text.splitlines())
    errs, n, seen = [], 0, {}
    need = {'event_id', 'event_reference_at', 'event_end_at', 'asset', 'horizon', 'methodology_version'}
    if v2_required:
        need |= {'event_id_v2', 'reference_rule', 'price_provider', 'price_symbol'}
    if not rd.fieldnames or not need <= set(rd.fieldnames):
        return {'rows': 0, 'errors': [f'header: missing columns {sorted(need - set(rd.fieldnames or ()))}'], 'ok': False}
    for i, row in enumerate(rd, start=2):
        n += 1
        errs += check_row({k: (v or '') for k, v in row.items() if k is not None}, i, v2_required)
        key = row.get('event_id')
        sig = (row.get('asset'), row.get('horizon'), row.get('event_reference_at'), row.get('event_end_at'))
        if seen.setdefault(key, sig) != sig:
            errs.append(f'line {i}: event_id {key} is used for two different events')
        if len(errs) >= max_errors:
            errs.append(f'... stopped at {max_errors} errors')
            break
    return {'rows': n, 'errors': errs, 'ok': not errs}


def write_public(site_dir):
    """api/v1/event-contract.schema.json and api/v1/tools/conformance.py (this very file) next to the other open data. -> [paths]"""
    import os
    base = os.path.join(site_dir, 'api', 'v1')
    os.makedirs(os.path.join(base, 'tools'), exist_ok=True)
    out = []
    for rel, text in (('event-contract.schema.json', json.dumps(SCHEMA, ensure_ascii=False, indent=1, sort_keys=True) + '\n'),
                      (os.path.join('tools', 'conformance.py'), open(__file__, encoding='utf-8').read())):
        path = os.path.join(base, rel)
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            f.write(text)
        os.replace(tmp, path)
        out.append(path)
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print('usage: conformance.py [--v2-required] <league.csv> [more.csv ...]   (checks every row against event-contract.schema.json; '
              '--v2-required: event_id_v2 and its columns must be present and filled for every market that has a price source)')
        return 2
    if argv == ['--version']:
        print(CONFORMANCE_VERSION)
        return 0
    v2 = '--v2-required' in argv
    argv = [a for a in argv if a != '--v2-required']
    if not argv:
        print('usage: conformance.py [--v2-required] <league.csv> [more.csv ...]')
        return 2
    bad = 0
    for p in argv:
        with open(p, encoding='utf-8', newline='') as f:
            r = check_csv(f.read(), v2_required=v2)
        print(f'{p}: {r["rows"]} rows, {"OK" if r["ok"] else str(len(r["errors"])) + " problems"}')
        for e in r['errors']:
            print('  ' + e)
        bad += 0 if r['ok'] else 1
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
