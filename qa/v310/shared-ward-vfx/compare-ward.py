import json,math
from pathlib import Path
a,b=[json.loads(Path(p,'results.json').read_text()) for p in ('whole-prev','whole-next')]
keys='t phase ward event hits actor ally targets other fallen errors sheet wards impacts oldImpacts slows slowPaint statusState blocked statusPaint'.split()
state=lambda r:[r[k] for k in keys]
c=lambda r:[x for x in r['rings'] if x['color']=='#8fe3ff']
other=lambda r:[x for x in r['rings'] if x['color']!='#8fe3ff']
assert len(a)==len(b)==2
out=[]
for x,y in zip(a,b):
 assert x['mode']==y['mode'] and x['init']==y['init'] and x['cast']==y['cast']
 t,w=x['trace'],y['trace']
 assert list(map(state,t))==list(map(state,w)),x['mode']
 assert list(map(other,t))==list(map(other,w))
 if x['mode']=='generic':
  seq=[r for r in w if r['ordinary']]
  assert seq and len(seq[0]['ordinary'])>=1 and not w[-1]['ordinary']
  for r,z in zip(t,w):
   assert len(c(r))==len(z['ordinary']) and not c(z)
  assert w[26]['actor']['absorb']>0 and w[28]['actor']['absorb']==0 and w[28]['ally']['absorb']>0
  assert len(w[28]['ordinary'])==1 and w[28]['actor']['hp']>0
 else:
  assert all(not z['ordinary'] for z in w)
  assert any(r['wards'] for r in w) and list(map(c,t))==list(map(c,w))
 out.append(dict(mode=x['mode'],cast=x['cast'],ticks=len(w),oldPeakCyan=max(len(c(z)) for z in t),newPeakCyan=max(len(c(z)) for z in w),newPeakArt=max(len(z['ordinary']) for z in w),existingSteelWardPeak=max(len(z['wards']) for z in w),afterDamageActor=w[28]['actor'],afterDamageAlly=w[28]['ally'],sameMechanics=True))
Path('verified-shared-ward.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
