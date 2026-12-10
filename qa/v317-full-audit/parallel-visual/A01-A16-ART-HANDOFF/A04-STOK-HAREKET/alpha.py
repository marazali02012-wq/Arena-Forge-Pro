from PIL import Image,ImageDraw
from pathlib import Path
from io import BytesIO
import base64,json,sys,hashlib
src=Path(sys.argv[1]).read_bytes();out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
card='afn_kehribar_sovalye'
def js(tag):
 line=next(x.strip() for x in src.splitlines() if x.strip().startswith(tag))
 return json.JSONDecoder().raw_decode(line[len(tag):].decode())[0]
meta=js(b'const geometry=')[card];em=js(b'const embedded=')
sheet=Image.new('RGB',(960,456),'#34404f'); d=ImageDraw.Draw(sheet); info={}
for row,state in enumerate(('walk','attack','hurt')):
 data=base64.b64decode(em[f'{card}/{state}'].split(',',1)[1]);a=Image.open(BytesIO(data)).convert('RGBA');info[state]={'sha':hashlib.sha256(data).hexdigest(),'frames':[]}
 for i in range(8):
  c=meta["cell"];x=(i%4)*c;y=(i//4)*c;img=a.crop((x,y,x+c,y+c))
  a64=img.getchannel('A').point(lambda n:255 if n>=64 else 0); b=a64.getbbox(); assert b
  sides=[a64.crop((0,0,c//2,c)).getbbox(),a64.crop((c//2,0,c,c)).getbbox()]
  info[state]['frames'].append({'frame':i,'bbox64':b,'alphaHalfBottom64':[a[3] if a else None for a in sides],'engineAnchors':meta[state][i]})
  t=img.resize((116,116),Image.Resampling.LANCZOS);xy=(i*120+2,row*152+23);sheet.paste(t,xy,t);d.text((i*120+4,row*152+6),f'{state.upper()} F{i}',fill='white')
sheet.save(out/'A04-STOK-ALFA.webp',quality=93)
(out/'ALFA.json').write_text(json.dumps({'meta':{'width':meta['width'],'height':meta['height'],'hover':meta['hover']},'states':info},indent=2)+'\n')

