from PIL import Image,ImageDraw
from pathlib import Path
from io import BytesIO
import base64,json,sys,hashlib
src=Path(sys.argv[1]).read_bytes();out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
card='afn_kirik_saat_efendisi'
def js(tag):
 line=next(x.strip() for x in src.splitlines() if x.strip().startswith(tag))
 return json.JSONDecoder().raw_decode(line[len(tag):].decode())[0]
meta=js(b'const geometry=')[card];em=js(b'const embedded=')
sheet=Image.new('RGB',(960,456),'#34404f'); d=ImageDraw.Draw(sheet); info={}
for row,state in enumerate(('walk','attack','hurt')):
 data=base64.b64decode(em[f'{card}/{state}'].split(',',1)[1]);a=Image.open(BytesIO(data)).convert('RGBA');info[state]={'sha':hashlib.sha256(data).hexdigest(),'frames':[]}
 for i in range(8):
  x=(i%4)*256;y=(i//4)*256;img=a.crop((x,y,x+256,y+256))
  b=img.getchannel('A').point(lambda n:255 if n>=64 else 0).getbbox(); assert b
  info[state]['frames'].append({'frame':i,'bbox64':b,'engineAnchors':meta[state][i]})
  t=img.resize((116,116),Image.Resampling.LANCZOS);xy=(i*120+2,row*152+23);sheet.paste(t,xy,t);d.text((i*120+4,row*152+6),f'{state.upper()} F{i}',fill='white')
sheet.save(out/'A10-STOK-ALFA.webp',quality=93)
(out/'ALFA.json').write_text(json.dumps({'meta':{'width':meta['width'],'height':meta['height'],'hover':meta['hover']},'states':info},indent=2)+'\n')
