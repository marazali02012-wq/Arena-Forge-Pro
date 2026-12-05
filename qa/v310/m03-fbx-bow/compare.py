"""Verify real engine parity, plus both release frames and origin matching on the phone-size raster."""
from pathlib import Path
import json,math,sys
def load(d):return json.loads(Path(d,'results.json').read_text())
a,b=map(load,sys.argv[1:])
assert len(a)==len(b)==14
metrics=[]
def mech(r):
 n={k:v for k,v in r.items()if k not in ('bow','muzzle','wrists','ash','flight')}
 n['shots']=[s[:6]for s in r['shots']]
 return n
for x,y in zip(a,b):
 assert x['init']==y['init'],y['mode']
 assert [mech(z)for z in x['trace']]==[mech(z)for z in y['trace']],(y['team'],y['lane'],y['mode'])
 sameart=lambda z:[(v[2],v[3],v[4]) for v in z]
 for u,v in zip(x['trace'],y['trace']):
  assert sameart(u['ash'])==sameart(v['ash']) and [(p[2],p[3],p[4])for p in u['flight']]==[(p[2],p[3],p[4])for p in v['flight']]
  assert not v['errors']
 shots=[(z,[s for s in z['shots']if s[1]==z['t']])for z in y['trace']]
 normal=[(r,s)for r,l in shots for s in l if y['mode'] in ('normal','shield','kill')]
 frost=next((r for r in y['trace']if r['flight']),None)
 for r,s in normal:
  assert r['bow'] and abs(r['bow'][0])<1e-5,(y['mode'],r['t'])
  assert r['muzzle'] and math.dist(r['muzzle'],s[-2:])<.03,(y['mode'],r['t'],r['muzzle'],s)
 if y['mode'] in ('normal','shield','kill'):assert normal,(y['mode'],y['team'])
 if y['mode'].startswith('skill'):
  assert frost and frost['bow'] and abs(frost['bow'][0])<1e-5
  effect=frost['flight'][0]
  assert math.dist([effect[0]/1.5,effect[1]/1.5],frost['muzzle'])<.05,(y['team'],y['lane'],effect,frost['muzzle'])
 if y['mode']=='other':
  assert all(r['bow'] is None for r in y['trace'])
  assert x['trace']==y['trace']
 if y['mode']=='cancel':assert not frost and all(not r['hits'] for r in y['trace'])
 seq=[]
 for z in y['trace']:
  if z['bow'] and z['wrists'] and z['bow'][0]<0:seq.append(round(math.dist(*z['wrists']),3))
 metrics.append({'team':y['team'],'lane':y['lane'],'width':y['w'],'mode':y['mode'],
  'ticks':len(y['trace']),'normalReleaseCount':len(normal),'normalReleaseT':[r['t'] for r,s in normal],
  'sampledWindHandSpacingPx':seq[:12],'frostRelease':frost['t'] if frost else None,
  'frostOrigin':frost['muzzle'] if frost else None,'normalDamage':[z[2]-z[3]for z in y['trace'][-1]['normal']],
  'frostDamage':[z['before']-z['after']for z in y['trace'][-1]['hits']]})
print(json.dumps({'cases':metrics,'pairedTicks':sum(z['ticks']for z in metrics)},indent=2))
