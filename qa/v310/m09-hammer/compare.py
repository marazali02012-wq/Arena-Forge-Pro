from pathlib import Path
import json,sys
def load(d):return json.loads(Path(d,'results.json').read_text())
old,new,bad=map(load,sys.argv[1:])
assert len(old)==len(new)==12 and old[:1]==bad
def canon(t):return {**t,'trace':[{**r,'oldShell':0,'paints':[p for p in r['paints'] if p['type'] not in ('forge','oldForge')]} for r in t['trace']]}
report=[]
for a,b in zip(old,new):
 assert canon(a)==canon(b),a['label']
 stamps=[]
 for x,y in zip(a['trace'],b['trace']):
  imgs=[p for p in y['paints'] if p['type']=='forge']
  trace_old=[p for p in x['paints'] if p['type']=='oldForge']
  assert not any(p['type']=='oldForge' for p in y['paints'])
  assert x['oldShell']==y['oldShell']==0
  if not imgs:
   if not trace_old:assert x==y,(a['label'],x['t'])
   continue
  assert len(imgs)==len(trace_old)==1,(a['label'],x['t'])
  assert len(y['hits'])==1 and 0<=y['t']-y['hits'][0]['t']<.50+1e-8
  assert imgs[0]['flip']==(1 if a['team']=='ally' else -1)
  stamps.append(imgs[0]['a'][0]//80)
 control=a['mode'] in ('cancel','vanish','basic')
 if control:assert not stamps,a['label']
 else:assert sorted(set(stamps))==list(range(10)),(a['label'],stamps)
 z=b['trace'][-1]
 report.append({'scenario':a['label'],'ticks':len(a['trace']),'damageRecords':z['hits'],'normalRecords':z['normal'],
                'target':z['target'],'frames':stamps,'chargeDraws':sum(r['charge'] for r in b['trace']),
                'dizzyDraws':sum(r['dizzy'] for r in b['trace'])})
print(json.dumps({'pairedScenarios':len(report),'ticks':sum(z['ticks'] for z in report),'corruptFallbackTicks':len(bad[0]['trace']),'report':report},indent=2))
