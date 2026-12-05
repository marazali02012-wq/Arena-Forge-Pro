from pathlib import Path
import hashlib,json,sys
def load(folder):return json.loads(Path(folder,'results.json').read_text())
left,right,bad,entryleft,entryright= map(load,sys.argv[1:])
assert len(left)==len(right)==12 and left[:1]==bad
assert entryleft==entryright and len(entryleft)==6
def strip(t):return {**t,'trace':[{**r,'paints':[p for p in r['paints'] if p['type'] not in ('heavy_impact','metal')]} for r in t['trace']]}
out=[]
for a,b in zip(left,right):
 assert strip(a)==strip(b),a['label']
 new_count=old_count=0
 hits=[m for m in b['trace'][-1]['normal'] if m['before']>m['after']]
 for x,y in zip(a['trace'],b['trace']):
  m=[p for p in y['paints'] if p['type']=='metal']
  w=a['mode'] in ('basic','lethal') and any(0<=y['t']-h['t']<.55 for h in hits)
  if not w:assert x==y,(a['label'],x['t'])
  if m:
   assert len(m)==1 and any(0<=y['t']-h['t']<.24+1e-7 for h in hits)
   assert m[0]['flip']==(1 if a['team']=='ally' else -1)
   assert not any(p['type']=='heavy_impact' for p in y['paints'])
  new_count+=len(m)
  old_count+=sum(p['type']=='heavy_impact' for p in x['paints'])
 if a['mode'] in ('basic','lethal'):
  assert new_count>=5*len(hits) and old_count>=new_count,(a['label'],new_count,old_count)
 else:assert new_count==0
 out.append({'case':a['label'],'ticks':len(a['trace']),'damage':[h['before']-h['after'] for h in hits],
             'newDraws':new_count,'oldHeavyDraws':old_count,'special':b['trace'][-1]['hits']})
entry=[]
for t in entryleft:
 assert len(t['trace'])==69
 entry.append({'case':t['kind'],'team':t['team'],'lane':t['lane'],
   'entryDraws':sum(p['key'].startswith('summon_circle') for r in t['trace'] for p in r['visuals']),
   'graveDraws':sum(p['key']=='grave' for r in t['trace'] for p in r['visuals']),'ticks':len(t['trace'])})
print(json.dumps({'pairedScenarios':12,'pairedTicks':840,'cases':out,'badAtlasTicks':len(bad[0]['trace']),'entry':entry,'entrySHA256':hashlib.sha256(Path(sys.argv[4],'results.json').read_bytes()).hexdigest()},indent=2))
