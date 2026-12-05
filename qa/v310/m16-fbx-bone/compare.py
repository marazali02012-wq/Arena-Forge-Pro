import json,math
from pathlib import Path
def read(d):return json.loads(Path(d,'results.json').read_text())
old,new,lite=map(read,('before-death','after-death','low-death'))
assert len(old)==len(new)==len(lite)==10
death=dict(pairs=0,ticks=0,actual_final_strikes=0,expected_misses=0,grave_paint_calls=0,faceted_death_ticks=0,low_power_new_facets=0)
for a,b,c in zip(old,new,lite):
 for k in ('w','team','lane','kind','init'):assert a[k]==b[k]==c[k],k
 assert len(a['trace'])==len(b['trace'])==len(c['trace'])==69
 for x,y,z in zip(a['trace'],b['trace'],c['trace']):
  for k in ('t','hits','fx','units','fallen','hidden','hasArt','stealth','first','alive','errors'):
   assert x[k]==y[k]==z[k],(a['kind'],a['team'],k,x[k],y[k],z[k])
  filt=lambda h:[q for q in h['visuals'] if q['key'] in ('grave','summon_circle','summon_circle_red','swordEntry')]
  assert filt(x)==filt(y)==filt(z),(a['kind'],a['team'],x['t'])
  assert not z['parts']
  death['ticks']+=1
  death['faceted_death_ticks']+=sum(v[5] is True for v in y['parts'])
  death['grave_paint_calls']+=sum(v['key']=='grave' for v in y['visuals'])
 death['pairs']+=1
 death['actual_final_strikes']+=len(b['trace'][-1]['hits'])
 death['expected_misses']+=b['kind']=='miss'
assert death['actual_final_strikes']==4 and death['expected_misses']==2
A,B=map(read,('normal-stock','after-normal'))
assert len(A)==len(B)==8
N=dict(pairs=len(A),ticks=0,normal_hits=0,normal_facet_ticks=0,max_rigid_length_error=0.0)
for a,b in zip(A,B):
 assert a['label']==b['label']
 for x,y in zip(a['trace'],b['trace']):
  for k in ('byId','hp','absorb','foeX','altX','t','x','p','prog','lane','normal','hits','events','errors'): assert x[k]==y[k],(b['label'],k,x[k],y[k])
  assert 420<=y['rig']<=1150 and len(y['ends'])==2 and y['scale']>0
  d=abs(math.dist(*y['ends'])/y['scale']-math.hypot(71-94,125-172))
  assert d<1e-4,d
  N['max_rigid_length_error']=max(d,N['max_rigid_length_error'])
  N['normal_facet_ticks']+=sum(v[5] is False for v in y['rendered'])
  N['ticks']+=1
 N['normal_hits']+=len(b['trace'][-1]['normal'])
assert N['normal_hits']==16
from PIL import Image
U,V=(Image.open(f).convert('RGBA') for f in ('atlas/spear.png','atlas-final/spear.png'))
assert U.size==V.size==(512,256)
pixels=0
for y in range(256):
 for x in range(256):
  u,v=U.getpixel((x,y)),V.getpixel((x,y))
  assert not U.getpixel((x+256,y))[3]
  w=V.getpixel((x+256,y))
  if w[3]:
   assert w==u and not v[3]
   pixels+=1
  else: assert u==v or u[3]==v[3]==0
assert pixels==B[0]['trace'][0]['rig']
out=dict(death=death,normal=N,total_paired_cases=death['pairs']+N['pairs'],total_paired_ticks=death['ticks']+N['ticks'],same_low_power_mechanics_cases=len(lite),original_blade_rgba_pixels=pixels,other_visible_pixels_changed=0)
q=Path('m15-smoke','results.json')
if q.exists():
 m15=read('m15-smoke'); old=read('../arena-m15/final')
 mech=('byId','hp','absorb','foeX','altX','t','x','p','prog','lane','normal','hits','events','errors')
 assert len(m15)==1
 for c in m15:
  d=next(z for z in old if z['label']==c['label'])
  assert len(c['trace'])==len(d['trace'])
  assert all(x[k]==y[k] for x,y in zip(c['trace'],d['trace']) for k in mech)
 out['m15_smoke']={'mechanics_pairs':len(m15),'ticks':sum(len(c['trace']) for c in m15)}
Path('results-proof.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
