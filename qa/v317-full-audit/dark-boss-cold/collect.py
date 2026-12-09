from pathlib import Path
import json
paths=('800','fixed-800')
srcs=('824c48ecd167d017512ef5b58803db7b9d236a42f7ac1e5a08e5b4ca5d54dce5','731240edabe68fce576dc0aec8abe9169eddb5556c50bf1f9f168fbfbbdb6b78')
out=[]
for i,(p,expected) in enumerate(zip(paths,srcs)):
 d=json.loads(Path(p,'result.json').read_text())
 assert d['sha256']==expected
 r=d['rows'][0]
 assert not r['errors'] and len(r['results'])==1 and r['results'][0]['v']=='win'
 assert r['after']['darkWins']-r['before']['darkWins']==1
 assert r['after']['credits']-r['before']['credits']==550 and r['after']['cups']-r['before']['cups']==32
 assert r['prewarm'][0]['hasSrc'] is False
 first=r['imperator'][0]
 if i:
  assert 2<=r['prewarm'][1]['t']<3 and r['prewarm'][2]['decoded']
  assert first['returned'] and first['type']=='atlas' and first['ownFallback']=='boss_bosluk_imparatoru'
  assert all(o['type']=='atlas' for o in r['imperator'])
 else:
  assert not first['returned'] and not first['before']['hasNorm'] and r['imperator'][1]['type']=='atlas'
 out.append({'case':p,'sha256':expected,'prewarm':r['prewarm'][:4],'first_two_draws':r['imperator'][:2],
 'result':r['results'][0],'profile':r['after']})
Path('SONUC.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
