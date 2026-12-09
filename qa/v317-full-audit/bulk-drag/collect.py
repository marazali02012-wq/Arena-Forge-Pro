from PIL import Image,ImageDraw
from pathlib import Path
import json
D=Path('proof');r=json.loads((D/'result.json').read_text())
out={'sha256':r['sha256'],'cases':[]}
img=Image.new('RGB',(960,372),'#131c28');d=ImageDraw.Draw(img)
for i,w in enumerate((740,800)):
 q=json.loads((D/f'{w}.json').read_text())
 for k in ('wrong','cancel','expensive'):
  a=q[k];assert a['after']['paid']==a['before']['paid'] and a['after']['hand']==a['before']['hand'] and a['after']['ally']==a['before']['ally'] and a['after']['drag'] is None
 v=q['valid']; t=v['after']['paid'][len(v['before']['paid']):]
 assert len(t)==1 and t[0]['ok'] and t[0]['before']-t[0]['after']==v['card'][2] and not q['errors'];assert len(v['after']['ally'])>len(v['before']['ally'])
 out['cases'].append({'width':w,'bad_field':not q['wrong']['during']['drag']['result']['fieldValid'],'energy_notice':q['expensive']['during']['drag']['result']['code'],'cancel_consumed':False,'paid':len(t),'energy_before':t[0]['before'],'energy_after':t[0]['after'],'new_units':len(v['after']['ally'])-len(v['before']['ally'])})
 for j,(name,label) in enumerate([('wrong-area','Saha disi'),('no-energy','Enerji yetersiz'),('valid','Gecerli konum')]):
  x=j*320;y=i*186
  d.text((x+5,y+4),f'{w} | {label}',fill='#ffe2a8')
  im=Image.open(D/f'{w}-{name}.png').convert('RGB');im.thumbnail((316,159))
  img.paste(im,(x+2,y+22))
img.save('SURUKLE.webp',quality=79)
Path('SONUC.json').write_text(json.dumps(out,indent=2)+'\n')
