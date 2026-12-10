from pathlib import Path
import json
import sys

phase26 = sys.argv[1:] == ['--phase26']
source_sha, candidate_sha, count = (
 ('a371fe8b3441e6c64cf68823df2ab179a1d80e7a20766c500293b1cb0599abb8',
  '94288aab232c8cac79231fd34aa474cab80f3d76756f90376e8cad36e0b14930', 72) if phase26 else
 ('920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c',
  '3d472ad5f2fcf6955e0eef09347b9f94d68bca3ab125042bd89613db85115b28', 12)
)
data={}
for w in (740,800):
 assert Path(f'red-{w}.exit').read_text().strip()=='1'
 assert Path(f'green-{w}.exit').read_text().strip()=='0'
 old,new=(json.loads(Path(f'{a}-{w}/result.json').read_text()) for a in ('red','green'))
 assert old['sha256']==source_sha
 assert new['sha256']==candidate_sha
 assert not old['errors'] and not new['errors'] and len(old['rows'])==len(new['rows'])==count
 data[w]=[]
 for x,y in zip(old['rows'],new['rows']):
  assert all(x[k]==y[k] for k in ('kind','target','team','hpBefore','hpAfter','shieldDelta','visible','killed','damageEvents')), (x,y)
  assert x.get('lane') == y.get('lane')
  assert x['visible'] and y['visible'] and not x['errors'] and not y['errors']
  d=x['hpBefore']-x['hpAfter']
  if d:
   assert x['fx']==y['fx']==.13 and x['rigHurt']==y['rigHurt'] and y['damageEvents']==1
  elif x['kind']=='prior':
   assert y['fx']==.061 and y['damageEvents']==0
  else:
   assert x['fx']>0 and y['fx']==0 and y['damageEvents']==0
   if y['rigHurt'] is not None:assert y['rigHurt']==0
  data[w].append(dict(scenario=y['kind'],unit=y['target'],team=y['team'],damage=d,shield=y['shieldDelta'],old=x['fx'],new=y['fx'],oldHurt=x['rigHurt'],newHurt=y['rigHurt']))
Path('FAZ26-SONUC.json' if phase26 else 'SONUC.json').write_text(json.dumps(data,indent=2)+'\n')
print(f'{2*count} scenarios, visual and HP invariants passed')
