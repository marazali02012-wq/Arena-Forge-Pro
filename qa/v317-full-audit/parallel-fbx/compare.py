"""Pair exact V317 QA renderer traces; only verified M08 recovery atlas may differ."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,sys
base,new=map(Path,sys.argv[1:3])
a,b=[json.loads((p/'trace.json').read_text()) for p in (base,new)]
assert a['rows'].keys()==b['rows'].keys() and len(b['rows'])==72
R={'before':a['sha'],'after':b['sha'],'equal_ticks':0,'results':{}}
for k,post in b['rows'].items():
 pre=a['rows'][k]
 assert len(pre)==len(post)==136 and all({n:v for n,v in x.items() if n!='atlas'}=={n:v for n,v in y.items() if n!='atlas'} for x,y in zip(pre,post)),k
 hit=3000-min(r['hp'][1] for r in post)
 differing=[(x,y) for x,y in zip(pre,post) if x['atlas']!=y['atlas']]
 if k.endswith('af37_golge_suikastci-special'):
  first=next(r['q'] for r in post if r['hp'][1]<3000)
  assert differing and all(x['atlas'] is None and y['q']>=first and y['phase']==3 and not y['stealth'] and 31<=y['atlas']<=39 for x,y in differing),k
 else:
  assert pre==post,k
  if k.endswith('-cut') or k.endswith('-stealth'):assert not hit,k
  if k.endswith('-stealth'): assert all(r['atlas'] is None for r in post),k
  if k.endswith('cuce_savasci-special') or k.endswith('kizil_duellocu-special'):
   assert hit>0 and any(r['bulk'] and r['phase']>0 for r in post),k
 R['equal_ticks']+=len(pre)
 R['results'][k]={'hpLoss':hit,'newFrames':len(differing),'cells':sorted(set(y['atlas'] for _,y in differing)), 'stealthTicks':sum(r['stealth'] for r in post)}
Path('SONUC.json').write_text(json.dumps(R,ensure_ascii=False,indent=2)+'\n')
grid=Image.new('RGB',(704,310),'#142032');caption=ImageDraw.Draw(grid)
for row,k in enumerate(('740-ally-0-af37_golge_suikastci-special','800-enemy-0-af37_golge_suikastci-special')):
 for col,(p,label,stage) in enumerate(((base,'Once','recover'),(new,'Sonra','recover'),(base,'Once','late'),(new,'Sonra','late'))):
  s=Image.open(p/f'{k}-{stage}.webp');w,h=s.size
  crop=s.crop((int(w*.35),int(h*.02),int(w*.65),int(h*.35))).resize((172,125),Image.Resampling.LANCZOS)
  x=col*176;y=row*155
  caption.text((x+3,y+4),f'{k[:3]} {label} {stage}',fill='#f2e5cc');grid.paste(crop,(x+2,y+22))
grid.save('KANIT.webp',quality=84)
print('PASS',len(R['results']),R['equal_ticks'],'mechanically identical ticks')

