from pathlib import Path
import math,json
a,b=[json.loads(Path(p,'results.json').read_text()) for p in ('slow-prev3','slow-next3')]
keys='t phase ward event hits actor ally targets other fallen errors sheet wards impacts oldImpacts slows activeRecipients'.split()
def game(r):return [r[k] for k in keys]
out=[]
assert len(a)==len(b)==2
for A,B in zip(a,b):
 assert A['team']==B['team'] and A['cast']==B['cast'] and A['init']==B['init'],(A['cast'],B['cast'])
 t,w=A['trace'],B['trace']
 assert len(t)==len(w)==103
 assert list(map(game,t))==list(map(game,w)),B['team']
 c=lambda r:[z for z in r['rings'] if z['color']=='#9fe9ff']
 other=lambda r:[x for x in r['rings'] if x['color']!='#9fe9ff']
 assert list(map(other,t))==list(map(other,w))
 for x,y in zip(t,w):
  n=sum(y['activeRecipients'])
  assert len(c(x))==n and len(y['slowPaint'])==n and not c(y)
 active=[y for y in w if y['slowPaint']]
 assert active and not w[0]['slowPaint'] and not w[-1]['slowPaint']
 assert all(not r['errors'] for r in w)
 assert all(math.isclose(v-active[0]['t'],3,abs_tol=.001) for v in active[0]['slows'])
 out.append(dict(team=B['team'],cast=B['cast'],firstStatusAt=active[0]['t'],lastPaintAt=active[-1]['t'],targets=list(active[0]['activeRecipients']),imageCount=len(active[0]['slowPaint']),ringCountBefore=len(c(next(x for x in t if x['t']==active[0]['t']))),ticks=len(w),sameGameplay=True))
Path('verified-slow.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
