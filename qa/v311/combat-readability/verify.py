"""Compare existing seeded Chromium runs. Arguments: normal-before after low-before after."""
import json
import sys
from pathlib import Path

BASE = 'e8fb3e42ec6dccfd09edf7619ecd16fa0891292d9158a304581e2be4c4dbb7d2'
CANDIDATE = '578fe00ea5c89c52a969d9122fbcd68e8bcdf9f08ce187b3ccbdd94ab275881e'

def load(root, mode):
    return json.loads((Path(root) / '51150' / f'{mode}.json').read_text())

rows = []
for low, roots in enumerate([sys.argv[1:3], sys.argv[3:5]]):
    for mode in ('tower', 'sky', 'echo'):
        a, b = [load(root, mode) for root in roots]
        assert (a['sha'], b['sha']) == (BASE, CANDIDATE)
        assert a['low'] == b['low'] == bool(low)
        assert a['level'] == b['level'] == 14
        assert a['errors'] == b['errors'] == []
        for k in ('moves', 'botActions', 'summary', 'resultText'):
            assert a[k] == b[k], (mode, low, k)
        # The Echo id embeds Date.now(); compare the persisted progression, not wall-clock id.
        for row in (*a['tally'], *b['tally']):
            for kv in row['after']['echoKeys']:
                if kv[0] == 'afpEchoV1':
                    profile = json.loads(kv[1])
                    profile.pop('lastRunId', None)
                    kv[1] = profile
        assert a['tally'] == b['tally'], (mode, low, 'tally')
        assert a['summary']['errors'] == 0
        assert not a['summary']['playing']
        assert a['qa']['calm'] == b['qa']['calm'] and a['qa']['calm']['numbers'] == 3
        assert a['qa']['busy']['events'] == b['qa']['busy']['events'] == 17
        assert a['qa']['busy']['numbers'] == 16
        assert 0 < b['qa']['busy']['numbers'] <= (5 if low else 7)
        assert 'MUHAFIZ' in a['qa']['busy']['text'] and 'MUHAFIZ' in b['qa']['busy']['text']
        t = a['summary']
        rows.append(dict(mode=mode, low=bool(low), seconds=t['time'],
                         ally=t['ally'], enemy=t['enemy'], numbers_before=a['qa']['busy']['numbers'],
                         numbers_after=b['qa']['busy']['numbers']))
print(json.dumps(rows, ensure_ascii=False, indent=2))
