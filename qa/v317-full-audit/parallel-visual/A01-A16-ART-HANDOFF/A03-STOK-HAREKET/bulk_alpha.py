from PIL import Image,ImageDraw
from pathlib import Path
from io import BytesIO
import base64,hashlib,json,sys
p=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(p).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
d=Path(sys.argv[2]);id='afn_toprak_yarici'
def obj(k):
 i=p.index(k)+len(k);return json.JSONDecoder().raw_decode(p[i:p.index(b'\n',i)].decode())[0][id]
m=obj(b'const afBulkAtlases=');g=obj(b'const afV318AtlasBounds=');raw=base64.b64decode(m.pop('src').split(',',1)[1]);assert hashlib.sha256(raw).hexdigest()==m['sha256']
i=Image.open(BytesIO(raw)).convert('RGBA');r={};sheet=Image.new('RGB',(960,288),'#34404f');draw=ImageDraw.Draw(sheet)
for j in range(len(g['bounds'])):
 x=j%8*80;y=j//8*80;img=i.crop((x,y,x+80,y+80));b=img.getchannel('A').point(lambda n:255 if n>=64 else 0).getbbox()
 if b:
  r[j]={'boundsAlpha64':b,'recordedAtlasBounds':g['bounds'][j]}
  if j<24:
   t=img.resize((80,80),Image.Resampling.NEAREST);xy=(j%8*120+2,j//8*96+15);sheet.paste(t,xy,t);draw.text((xy[0],xy[1]-13),f'M07 F{j}',fill='white')
sheet.save(d/'A03-M07-ALFA.webp',quality=93)
(d/'M07-ALFA.json').write_text(json.dumps({'atlas':m,'nativeSize':i.size,'registeredBase':g['base'],'referenceHeight':g['height'],'frames':r},indent=2)+'\n')
