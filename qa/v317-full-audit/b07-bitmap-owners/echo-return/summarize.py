from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
p=Path(__file__).resolve().parent;x=json.loads((p/'800/result.json').read_text())
assert (p/'800.exit').read_text().strip()=='0'
assert x['sha256']=='7f5df7255ff7042a404fe3d3081e886e9acee9221605281116e1fd574cb6baac'
a,=x['rows']; assert len(a['waves'])==3 and len(a['results'])==1
assert all(w['hp_before']==w['hp_after'] for w in a['waves'])
assert not a['errors'] and a['results'][0]['v']=='win'
assert a['after']['stage']==a['before']['stage']+1 and a['after']['dust']-a['before']['dust']==2
assert a['results'][0]['gain']['credits']==38 and a['return_menu']['visible'] and 'YANKI' in a['return_menu']['text']
data={'sha256':x['sha256'],'width':a['width'],'height':360,'drags':a['drags'],'completed_waves':len(a['waves'])+1,'before':a['before'],'after':a['after'],'gain':a['results'][0]['gain'],'waves':a['waves'],'return_menu':a['return_menu'],'errors':a['errors']}
for k in ('bitmap_before','bitmap_after'):
 data[k]={k:dict(outstanding=v['bytesCreated']-v['bytesExplicitlyClosed'],pending=v['pending']) for k,v in a[k].items()}
assert all(v['outstanding']==0 and v['pending']==0 for v in data['bitmap_after'].values())
(p/'SONUC.json').write_text(json.dumps(data,indent=2)+'\n')
out=Image.new('RGB',(740,193),'#151821');d=ImageDraw.Draw(out);font=ImageFont.truetype('DejaVuSans.ttf',12)
for i,(stem,title) in enumerate([('800-result','Dört dalga · tek zafer'),('800-returned','DEVAM · Yankı İstilası')]):
 im=Image.open(p/'800'/f'{stem}.png').convert('RGB'); im.thumbnail((366,170)); out.paste(im,(4+i*370,20));d.text((4+i*370,3),title,fill='white',font=font)
out.save(p/'ONIZLEME.webp',quality=76,method=6)
print(data['before'],data['after'],data['bitmap_before'],data['bitmap_after'])
