from pathlib import Path
from PIL import Image,ImageDraw
import json,sys
base,new,dest=map(Path,sys.argv[1:])
old=json.loads((base/'trace.json').read_text());candidate=json.loads((new/'trace.json').read_text())
assert old['rows'].keys()==candidate['rows'].keys() and len(old['rows'])==36
keys=('q','t','phase','hp','x','slow','hits','portal','err')
summary={'old':old['sha'],'new':candidate['sha'],'pairs':{},'ticks':0}
for k,a in old['rows'].items():
 b=candidate['rows'][k];assert len(a)==len(b)==58
 assert all(all(x[n]==y[n] for n in keys) for x,y in zip(a,b)),k
 assert all([[u['p'] for u in x['arrow']]==[u['p'] for u in y['arrow']] for x,y in zip(a,b)]),k
 summary['ticks']+=len(a)
 variant=k.rsplit('-',1)[1]
 if variant=='normal':
  assert a==b and min(r['hp'][1] for r in b)<3000,k
 elif variant=='cut':
  assert all(r['hp'][1]==3000 and not r['arrow'] and (r['phase']==1 or not r['grip']) for r in b),k
 else:
  launch=next(r for r in b if any(u['p']==0 for u in r['arrow']))
  oldLaunch=a[launch['q']-1]
  assert not oldLaunch['grip'] and launch['grip']
  assert all(not r['grip'] for r in a) 
  assert min(r['hp'][1] for r in b)==2987
  assert max(r['slow'] for r in b)>10
  summary['pairs'][k]={'impact':13,'launch':launch['t'],'windPoses':sum(bool(r['grip']) for r in b if r['phase']==1),
   'stockArrowStroke':bool(oldLaunch['arrow'][0]['end']),'candidateArrowStroke':bool(launch['arrow'][0]['end'])}
out=Image.new('RGB',(768,232),'#1b2430');d=ImageDraw.Draw(out)
for row,k in enumerate(('740-ally-0-special','800-enemy-0-special')):
 for col,(p,tag,phase) in enumerate(((base,'ÖNCE','wind'),(new,'SONRA','wind'),(base,'ÖNCE','release'),(new,'SONRA','release'))):
  src=Image.open(p/f'{k}-{phase}.webp');w=src.width
  tile=src.crop((w*.35,31,w*.64,117)).resize((188,91),Image.Resampling.LANCZOS)
  x=192*col;y=116*row
  d.text((x+3,y+2),f'{k.split("-")[0]} {tag} {phase}',fill='#f0ded1');out.paste(tile,(x+2,y+20))
out.save(dest/'GORSEL.webp',quality=87)
(dest/'SONUC.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(summary)
