"""Compare controlled approaches and check all nine real mode entries reached results."""
import json
import sys
from pathlib import Path

def load(p):
    return json.loads(Path(p).read_text())

old, new = map(load, sys.argv[1:3])
root = Path(sys.argv[3]) if len(sys.argv)>3 else None
modes = {'tower','sky','echo','campaign'}
all_modes = modes | {'arena','dark','secret','flag','boss'}
assert not old['errors'] and not new['errors']
assert len(old['cases']) == len(new['cases']) == 84
changed, unchanged = [], []
for a, b in zip(old['cases'], new['cases']):
    assert all(a[k]==b[k] for k in ('mode', 'type', 'lane', 'team'))
    affected = a['mode'] in modes and a['type']=='af37_kilicli_asker'
    assert a['setup']['baseReach'] == b['setup']['baseReach']
    assert a['hits'] == b['hits'] and a['hits'] > 0
    af, bf = a['trace'][-1], b['trace'][-1]
    assert (af['aHp'],af['bHp']) == (bf['aHp'],bf['bHp'])
    if affected:
        assert b['min'] > a['min']
        assert min(b['setup']['clearance']) > 0
        assert max(b['setup']['clearance']) <= min(b['setup']['baseReach'])
        changed.append(dict(mode=a['mode'],team=a['team'],lane=a['lane'],before=a['min'],after=b['min'],hits=b['hits']))
    else:
        assert abs(a['min'] - b['min']) < 1e-6
        assert a['setup']['clearance'] == b['setup']['clearance']
        unchanged.append(a['mode'])
full = []
for mode in sorted(all_modes) if root else ():
    m = load(root / (mode + '.json'))
    assert len(m['tally']) == 1 and not m['errors'] and m['summary']['errors'] == 0, mode
    assert not m['summary']['playing'], mode
    assert m['moves'], mode
    full.append(dict(mode=mode,won=m['tally'][0]['result'],seconds=m['summary']['time'],terminal=True))
print(json.dumps(dict(affected=changed,unchanged=len(unchanged),matches=full),indent=2))
