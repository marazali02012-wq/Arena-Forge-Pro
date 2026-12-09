from pathlib import Path
import json
x={}
for w in (740,800):
 variants={}
 for which in ('red','green'):
  expect='1' if which=='red' else '0'
  assert Path(f'{which}-{w}.exit').read_text().strip()==expect
  rec=json.loads(Path(f'{which}-{w}/result.json').read_text())
  r=rec['rows'][0]
  assert r['width']==w and len(r['results'])==1 and not r['errors']
  assert r['results'][0]['mode']=='tower' and r['results'][0]['v']=='win'
  assert r['afterReplay']==r['after'] and r['after']['floor']==2 and r['before']['floor']==1
  assert r['after']['credits']-r['before']['credits']==244 and r['after']['cups']==r['before']['cups']
  a,b=r['replay']; assert b['called'] and a['pool']['ready']>0 and a['pool']['pending']==0
  assert b['pool']['bytes']==(a['pool']['bytes'] if which=='red' else 0)
  assert b['pool']['ready']==(a['pool']['ready'] if which=='red' else 0)
  variants[which]={'sha256':rec['sha256'],'button':r['button'],'bytes_before':a['pool']['bytes'],'bytes_after':b['pool']['bytes'],'win_at_sim_s':r['results'][0]['sec'],'won_once':r['afterReplay'],'js_errors':r['errors']}
 x[w]=variants
Path('SONUC.json').write_text(json.dumps(x,indent=2)+'\n')
print(json.dumps(x))
