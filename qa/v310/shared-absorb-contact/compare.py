from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
import json,sys
base,new=map(Path,sys.argv[1:3]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
def get_json(p):return json.loads((p/'absorb-contact.json').read_text())
a,b=get_json(base),get_json(new)
assert len(a)==len(b)==8
def mech(r):return {k:v for k,v in r.items() if k not in ('beforeStroke','afterStroke','beforeFacet','afterFacet')}
assert [mech(r) for r in a]==[mech(r) for r in b]
font=ImageFont.truetype('DejaVuSans.ttf',19)
micro=ImageFont.truetype('DejaVuSans.ttf',16)
def tile(f,team):
 im=Image.open(f).convert('RGB')
 w,h=im.size; ym=.26 if team=='ally' else .50
 return im.crop((int(.365*w),max(0,int((ym-.15)*h)),int(.655*w),int((ym+.17)*h))).resize((360,200),Image.Resampling.LANCZOS)
board=Image.new('RGB',(744,467),'#151b24')
d=ImageDraw.Draw(board);d.text((12,5),'Önce: çizgi',font=font,fill='white');d.text((384,5),'Sonra: çatlayan kalkan kristali',font=font,fill='white')
for j,team in enumerate(('ally','enemy')):
 for k,p in enumerate((base,new)):
  y=28+j*218;x=6+k*372
  board.paste(tile(p/(team+'-contact')/'002.jpg',team),(x,y))
 d.text((12,y+200),'Dost' if team=='ally' else 'Rakip',font=micro,fill='#cde6ec')
board.save(out/'CONTACT.webp',quality=92)
for j,team in enumerate(('ally','enemy')):
 for i in range(16):
  x=Image.new('RGB',(744,248),'#151b24'); d=ImageDraw.Draw(x)
  d.text((12,5),'Önce',font=font,fill='white'); d.text((384,5),'Sonra',font=font,fill='white')
  for k,p in enumerate((base,new)):
   x.paste(tile(p/(team+'-contact')/f'{i:03}.jpg',team),(6+k*372,29))
  d.text((12,230),'Dost kalkanı' if team=='ally' else 'Rakip kalkanı',font=micro,fill='#cde6ec')
  x.save(out/f'{j*16+i:03}.jpg',quality=91)
(out/'COMPARE.json').write_text(json.dumps({'mechanicsEqual':True,'stock':a,'candidate':b},ensure_ascii=False,indent=2)+'\n')
