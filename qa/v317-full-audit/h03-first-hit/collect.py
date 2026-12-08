from pathlib import Path
import json
from PIL import Image,ImageDraw
results={'hits':[],'graves':[]}
out=Image.new('RGB',(825,670),'#141f2a');draw=ImageDraw.Draw(out)
def image(p,n,x,y):
 im=Image.open(p/f'{n:03}.jpg').convert('RGB');w,h=im.size
 im=im.crop((round(w*.27),65,round(w*.74),220));im.thumbnail((260,122))
 out.paste(im,(x+(260-im.width)//2,y))
for row,p in enumerate(map(Path,('740-ally','800-enemy','death-740','death-800'))):
 d=json.loads((p/'clip.json').read_text());fs=d['trace'];i=d['first'];a=fs[i]
 stages=((i-1,'HAZIRLIK'),(i,'ISABET'),(i+3,'TOPARLANMA')) if not p.name.startswith('death') else ((i,'MEZAR'),(i+22,'SAHADA'),(i+68,'SURE DOLDU'))
 for j,(n,label) in enumerate(stages):
  y=row*165;x=j*275;draw.text((x+7,y+6),f'{p.name.upper()} · {label}',fill='#ffda94');image(p,n,x+6,y+30)
for w in (740,800):
 for side in ('ally','enemy'):
  p=Path(f'{w}-{side}')
  d=json.loads((p/'clip.json').read_text());a=d['trace'];i=d['first'];h=a[i]
  assert abs(h['hitAt']-h['t'])<1e-7 and abs(h['tau'])<1e-7 and h['attackWeight']>=.95
  assert a[i-1]['tau']<0 and a[i-1]['hits']==0 and a[i-1]['enemyHp']-h['enemyHp']==72
  hit_reaction=a[i+1]['enemyHurt']; assert hit_reaction>.05
  assert all(.0<f['tau']<1 for f in a[i+1:i+9])
  if side=='enemy':assert a[i+1]['enemyHits']==1 and a[i+1]['hp']<h['hp']
  results['hits'].append({'width':w,'team':side,'lane':d['lane'],'hitAt':round(h['t'],3),'damage':72,'recoveryFrames':8,'opposingHit':a[i+1]['enemyHits']==1,'hurtPeak':round(hit_reaction,4)})
 p=Path(f'death-{w}');d=json.loads((p/'clip.json').read_text());f=d['trace'];i=d['first'];a=f[i];b=next(x for x in f[i:] if not x['graves']);g=a['graves'][0]
 assert not a['aliveEnemy'] and a['corpses']==0 and len(a['graves'])==1 and g['lane']==d['lane']
 assert g['id']=='af37_agir_zirhli' and abs(g['x']-a['enemyX'])<1e-7
 assert abs(b['t']-a['t']-2.44)<.041
 assert all(x['corpses']==0 and len(x['graves'])<=1 for x in f[i:])
 results['graves'].append({'width':w,'lane':d['lane'],'team':g['team'],'x':round(g['x'],6),'graveSeconds':round(b['t']-a['t'],2),'nonGraveCorpses':0})
out.save('VURUS.webp',quality=77)
Path('SONUC.json').write_text(json.dumps(results,indent=2)+'\n')
print(results)
