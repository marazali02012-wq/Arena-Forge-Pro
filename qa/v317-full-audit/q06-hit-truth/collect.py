from pathlib import Path
import json
data={}
for w in (740,800):
 assert Path(f'red-{w}.exit').read_text().strip()=='1'
 assert Path(f'green-{w}.exit').read_text().strip()=='0'
 old,new=(json.loads(Path(f'{a}-{w}/result.json').read_text()) for a in ('red','green'))
 assert old['sha256']=='920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c'
 assert new['sha256']=='3d472ad5f2fcf6955e0eef09347b9f94d68bca3ab125042bd89613db85115b28'
 assert not old['errors'] and not new['errors'] and len(old['rows'])==len(new['rows'])==12
 data[w]=[]
 for x,y in zip(old['rows'],new['rows']):
  assert all(x[k]==y[k] for k in ('kind','target','team','hpBefore','hpAfter','shieldDelta','visible','killed','damageEvents')), (x,y)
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
Path('SONUC.json').write_text(json.dumps(data,indent=2)+'\n');print('24 scenarios, visual and HP invariants passed')
