import json,sys
from pathlib import Path
a,b,g=map(lambda p:json.loads(Path(p).read_text()),sys.argv[1:4])
keys='t x enemyX hp enemyHp hits facing phase enemyStun effects quake hitAt commanders'.split()
r={'base':a['file_sha'],'candidate':b['file_sha'],'cases':[],'isabet':0,'steps':0,'burial':len(g['cases']),'max_visible_height_ratio_delta':0,'renderer':'Chromium Canvas 2D'}
assert len(a['cases'])==len(b['cases'])==len(g['cases'])==12
assert not a['errors'] and not b['errors'] and not g['errors']
assert all(v['graveDraw']>=1 and not v['live'] and v['fallen'] for v in g['cases'])
for x,y in zip(a['cases'],b['cases']):
 k={key:y[key] for key in ('width','team','lane')}
 assert k=={key:x[key] for key in k}
 p,q=x['trace'],y['trace']; assert len(p)==len(q)==130
 hit=[]
 for i,(s,t) in enumerate(zip(p,q)):
  assert all(s[k]==t[k] for k in keys) and s['commanders']==['valen','valen'],(k,i)
  assert not s['err'] and not t['err']
  r['steps']+=1
  if i and t['hits']>q[i-1]['hits']:
   assert t['atlas']['state']=='attack' and t['atlas']['frame']==3
   hit.append({'tick':i,'second':t['t'],'after_hp':t['enemyHp'],'frame':t['atlas']['frame']})
 ratio=abs(q[42]['vis']['top']/p[42]['vis']['top']-1)
 r['max_visible_height_ratio_delta']=max(r['max_visible_height_ratio_delta'],ratio)
 r['isabet']+=len(hit);r['cases'].append(dict(k,hits=hit))
assert r['steps']==1560 and r['isabet']==48 and r['burial']==12
print(json.dumps(r,indent=2))
