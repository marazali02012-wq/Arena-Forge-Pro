from pathlib import Path
from collections import Counter
import json
j=lambda n:json.loads(Path(n,'results.json').read_text())
a,b=j('prev'),j('next')
def c(r): return [r[k] for k in ('t','phase','ward','event','hits','actor','ally','targets','other','fallen','errors')]
cyan=lambda r:sum(x['color']=='#8fe3ff' for x in r['rings'])
facts=[]
for x,y in zip(a['results'],b['results']):
 assert x['team']==y['team'] and x['init']==y['init']
 assert list(map(c,x['trace']))==list(map(c,y['trace']))
 hit=next(t for t in y['trace'] if t['event'] is not None)
 old=next(t for t in x['trace'] if t['t']==hit['t'])
 assert cyan(old)==2 and cyan(hit)==0 and len(hit['wards'])==2
 assert all(z['side']==(1 if y['team']=='ally' else -1) for z in hit['wards'])
 assert all(not t['wards'] for t in y['trace'] if t['t']<hit['t'] or t['t']>=hit['ward'])
 assert all(not t['wards'] or t['actor']['absorb']>0 or t['ally']['absorb']>0 for t in y['trace'])
 assert all(t['errors']==0 for t in y['trace'])
 facts.append({'team':y['team'],'ticks':len(x['trace']),'oldCyanRingsAtImpact':cyan(old),'newCyanRingsAtImpact':cyan(hit),'newWardImageCount':len(hit['wards']),'castAt':hit['t'],'expiresAt':hit['ward'],'hits':hit['hits']})
assert a['flagged']['rings']==b['flagged']['rings'] and not b['flagged']['wards']
assert a['consumed']['actor']['absorb']==b['consumed']['actor']['absorb']==0
assert c(a['consumed'])==c(b['consumed'])
assert cyan(a['consumed'])==1 and len(b['consumed']['wards'])==1   # ally's separate shield remains
rings=Counter(r['color'] for r in b['flagged']['rings'])
print(json.dumps(facts,indent=2))
print('Other, controlled state rings:',dict(rings))
for key in ['steel_brace','steel_wall','steel_slam']:
 assert any(x['k']==key and x['empty'] for group in ('cue','vfx') for x in a['source'][group]),key
print('PASS: source-specific replacement, unchanged unrelated states, consumed/expiry behavior')
out={ 'battles':facts,'otherStatesByStrokeColor':dict(rings),'renderers':a['source'],'assetSize':Path('m02-ward.webp').stat().st_size }
Path('verified.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
