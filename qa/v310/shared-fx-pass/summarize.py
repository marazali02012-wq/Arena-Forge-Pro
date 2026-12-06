import json,sys
from pathlib import Path
from collections import Counter
R=Path(sys.argv[1])
spells=json.loads((R/'spells/casts.json').read_text())
inventory=json.loads((R/'inventory.json').read_text())
roster=json.loads((R/'roster-sources.json').read_text())
gait=json.loads((R/'gait-metrics.json').read_text())
assert len(spells)==50
assert set(Counter(r['id'] for r in spells).values())=={2}
assert set(r['id'] for r in spells)=={s['id'] for h in inventory['heroes'] for s in h['spells']}
assert len(inventory['cards'])==len(roster)==59
assert len(gait)==12 and all(x['steps']==135 and x['errors']==0 for x in gait)
out=[]
for r in spells:
 p=r['pre']; a,b,c=r['checkpoints']
 assert not a['done'] and b['done'] and c['done']
 assert p['fx'] in a['active']
 short={k:r[k] for k in ('id','team','lane','lv')}
 short.update(name=p['name'],fx=p['fx'],aim=p['aim'],operations=p['ops'],delaySeconds=round(p['delay'],2),
             hpLoss=[p['initial'][i][0]-c['st'][i][0] for i in range(len(p['initial']))],
             damage=c['dealt'],hits=c['hits'],absorb=[x[2] for x in c['st']],spawned=c['spawned'],
             eventLifecycle=[a['done'],b['done'],c['done']])
 out.append(short)
(R/'casts-brief.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
print('casts',len(spells),'gait',sum(x['steps'] for x in gait),'cards',len(roster),'arenas',len(inventory['stages']))
for card in {x['card'] for x in gait}:
 sel=[x for x in gait if x['card']==card]
 print(card,'stablePairMin',min(x['stable'] for x in sel),'max',max(x['stable_max'] for x in sel),'early', [x['early_max'] for x in sel],'end',[x['end_max'] for x in sel])
