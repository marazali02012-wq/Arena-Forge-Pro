from pathlib import Path
import json,sys
def load(d):return json.loads(Path(d,'results.json').read_text())
a,b,bad,c,d=map(load,sys.argv[1:])
assert len(a)==len(b)==12 and bad==a[:1]
def remove(t,*k):return {**t,'trace':[{**r,'paints':[p for p in r['paints'] if p['type'] not in k]} for r in t['trace']]}
results=[]
for x,y in zip(a,b):
 assert remove(x,'dagger_stab')==remove(y,'needle','dagger_stab'),x['label']
 valid=[h for h in y['trace'][-1]['normal'] if h['before']>h['after'] and not h['ambush']]
 n=0
 for rr,ss in zip(x['trace'],y['trace']):
  needle=[z for z in ss['paints'] if z['type']=='needle']
  window=any(0<=ss['t']-h['t']<.32+1e-8 for h in valid) and y['mode']=='basic'
  if not window:assert rr==ss,(x['label'],rr['t'])
  if not needle:continue
  n+=len(needle)
  assert len(needle)==1 and y['mode']=='basic'
  assert any(0<=ss['t']-h['t']<.18+1e-8 for h in valid)
  assert needle[0]['flip']==(1 if y['team']=='ally' else -1)
  assert not any(z['type']=='dagger_stab' for z in ss['paints'])
 if y['mode']=='basic':
  assert [h['before']-h['after'] for h in valid]==[26,26],(x['label'],valid)
  assert n>=4,x['label']
 else:assert not n
 results.append({'case':x['label'],'ticks':len(x['trace']),'normal':y['trace'][-1]['normal'],'newDraws':n})
assert len(c)==len(d)==6
first=[]
for x,y in zip(c,d):
 n=0
 mark=[]
 for r,s in zip(x['trace'],y['trace']):
  a=[z for z in r['visuals'] if z['key']=='dagger_stab']
  b=[z for z in s['visuals'] if z['key']=='needle']
  subsequent=x['kind']=='ambush' and next(z[4] for z in s['units'] if z[1]=='af37_kilicli_asker')<=4936
  if subsequent:
   assert {**r,'visuals':[z for z in r['visuals'] if z['key']!='dagger_stab']}=={**s,'visuals':[z for z in s['visuals'] if z['key']!='needle']}
   n+=len(b)
  else:
   assert r==s,(x['team'],x['kind'],r['t'])
   if a:mark.append(r['t'])
 assert len(mark)==(8 if x['kind']=='ambush' else 0)
 first.append({'team':x['team'],'case':x['kind'],'newDraws':n,'ticks':len(x['trace'])})
print(json.dumps({'matched':results,'corruptTicks':50,'realDeploy':first},indent=2,ensure_ascii=False))
