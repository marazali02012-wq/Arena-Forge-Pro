"""Compare exact renderer traces; only emergence atlas index can differ."""
from pathlib import Path
from PIL import Image,ImageDraw
import json
import sys
base,new=map(Path,sys.argv[1:])
a,b=[json.loads((p/'trace.json').read_text()) for p in (base,new)]
assert a['rows'].keys()==b['rows'].keys() and len(b['rows'])==60
R={'before':a['sha'],'after':b['sha'],'equal_ticks':0,'results':{}}
for k,post in b['rows'].items():
 pre=a['rows'][k]
 assert len(pre)==len(post)==74 and all({n:v for n,v in x.items() if n!='atlas'}=={n:v for n,v in y.items() if n!='atlas'} for x,y in zip(pre,post)),k
 hit=3000-min(r['hp'][1] for r in post)
 buried=[r for r in post if r['tunnel']]
 differing=[(x,y) for x,y in zip(pre,post) if x['atlas']!=y['atlas']]
 if k.endswith('afn_toprak_yarici-special'):
  first=next((r['q'] for r in post if r['hp'][1]<3000),None)
  assert hit>0 and first and differing and buried,k
  assert all(x['atlas'] is None and y['q']>=first and y['phase']==3 and y['travel'] and not y['tunnel'] and 30<=y['atlas']<=39 for x,y in differing),k
  assert all(r['atlas'] is None for r in buried),k
 else:
  assert pre==post,k
  if k.endswith('-cut'):assert not hit and not buried,k
  else:assert hit>0 and any(r['atlas'] is not None for r in post),k
 R['equal_ticks']+=len(pre)
 R['results'][k]={'hpLoss':hit,'buriedTicks':len(buried),'emergePaints':len(differing),'atlasFrames':sorted(set(y['atlas'] for _,y in differing))}
Path('SONUC.json').write_text(json.dumps(R,ensure_ascii=False,indent=2)+'\n')
grid=Image.new('RGB',(704,322),'#142032');caption=ImageDraw.Draw(grid)
for row,k in enumerate(('740-ally-0-afn_toprak_yarici-special','800-enemy-0-afn_toprak_yarici-special')):
 for col,(p,label,stage) in enumerate(((base,'Önce','recover'),(new,'Sonra','recover'),(base,'Önce','late'),(new,'Sonra','late'))):
  s=Image.open(p/f'{k}-{stage}.webp');w,h=s.size
  # Two combatants start near center; choose elevated lane on both teams.
  crop=s.crop((int(w*.375),int(h*.055),int(w*.637),int(h*.33))).resize((172,128),Image.Resampling.LANCZOS)
  x=col*176;y=row*161
  caption.text((x+5,y+4),f'{k[:3]} · {label} · {stage}',fill='#f2e5cc')
  grid.paste(crop,(x+2,y+24))
grid.save('KANIT.webp',quality=86)
print('PASS',len(R['results']),R['equal_ticks'],'equivalent gameplay ticks', sorted({v['emergePaints'] for v in R['results'].values()}))
