import json,re
from pathlib import Path
d=json.loads(Path('proof-fixed/result.json').read_text())
assert not d['errors'] and d['sha256']=='d93bc45a35d05f3785d9d2450fa7a459cb93ae616edce052f7460b402f1e37c3'
assert sorted(r['consensus'] for r in d['result'])==['loss','win']
assert all(r['resultApplied'] and r['reason']=='portal' and not r['conceded'] for r in d['result'])
for a,b in zip(d['start'],d['result']):
    assert a['room']==b['room']
    for k in ('credits','trophies','xp','chests','daily','dailyBattles','weekBattles','settled'):
        assert a[k]==b[k],k
    for row in (a,b):
        row['room']='local-test-room'
        # Keep the fact of daily equality without individual fixture mission records.
        del row['daily']
    assert 'trophy_update' not in b['net']
s=Path('server.log').read_text()
assert 'min 600s' in s and 'LOCAL_RPC_COUNT=' not in s
d['rewardCriteriaFixture']='min 600 seconds; local only'
d['localServerRpcCalls']=0
d['dailyEqual']=True
Path('SONUC.json').write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
