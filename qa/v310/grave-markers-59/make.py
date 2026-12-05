from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import json,math,hashlib,random,sys
D=Path(__file__).resolve().parent
REG=next(p for p in [D.parent/'whole-fx/whole-fx-registry.json',D.parent/'qa/v310/whole-fx/whole-fx-registry.json'] if p.is_file())
CARDS=json.loads(REG.read_text())['cards']
LINES=[s for s in (D/'designs.txt').read_text().splitlines() if s and not s.startswith('#')]
assert len(CARDS)==len(LINES)==59 and len(set(LINES))==59
# Each head profile extrudes real volume. Coordinates here are normalized X / height.
HEAD={
 'arch':[(-1,0),(1,0),(1,.63),(.8,.85),(.46,.98),(0,1),(-.46,.98),(-.8,.85),(-1,.63)],
 'wind':[(-.92,0),(.92,0),(.72,.33),(.56,.68),(.96,1),(.39,.91),(-.27,.7),(-.75,.5)],
 'targe':[(-.85,0),(.85,0),(1,.30),(1,.83),(.68,.86),(0,1),(-.68,.86),(-1,.83),(-1,.30)],
 'spire':[(-.86,0),(.86,0),(.78,.64),(.5,.79),(.36,.9),(0,1),(-.36,.9),(-.50,.79),(-.78,.64)],
 'step':[(-1,0),(1,0),(1,.65),(.76,.65),(.76,.86),(.56,.86),(.56,1),(-.56,1),(-.56,.86),(-.76,.86),(-.76,.65),(-1,.65)],
 'split':[(-1,0),(1,0),(.93,.74),(.60,.91),(.34,1),(.04,.81),(-.21,.93),(-.57,.83),(-1,.69)],
 'gate':[(-1,0),(1,0),(1,.98),(.69,1),(.58,.85),(-.58,.85),(-.69,1),(-1,.98)],
 'cap':[(-.75,0),(.75,0),(.58,.64),(1,.72),(.89,.90),(.52,1),(-.52,1),(-.89,.90),(-1,.72),(-.58,.64)],
 'root':[(-1,0),(1,0),(.73,.27),(.82,.73),(.34,.97),(.08,.88),(-.36,1),(-.8,.82),(-.65,.44)],
 'horn':[(-.90,0),(.9,0),(.75,.67),(1,1),(.59,.92),(.42,.74),(-.42,.74),(-.59,.92),(-1,1),(-.75,.67)],
 'prism':[(-.73,0),(.73,0),(1,.47),(.70,.78),(.21,1),(-.25,.96),(-.83,.72),(-1,.38)]
}
MATS={'violet':((86,85,113),(177,160,195)),'jade':((63,94,86),(140,190,164)),'frost':((70,103,122),(166,207,219)),
 'sky':((68,90,112),(175,202,221)),'iron':((79,88,94),(171,183,192)),'storm':((78,79,112),(179,173,222)),
 'ink':((58,66,76),(163,154,181)),'bronze':((102,84,65),(199,167,116)),'moss':((76,88,70),(166,179,129)),
 'pearl':((101,103,104),(211,205,182)),'stone':((90,90,86),(182,177,158)),'ember':((100,76,71),(211,153,122))}
S=72;AA=3;A=S*AA;COL=8
def clamp(c):return max(0,min(255,round(c)))
def shade(c,g):return tuple(clamp(v*g) for v in c)
def proj(p):
 x,y,z=p;return ((S*.49+(x*.96+y*.265)*52)*AA,(S*.885+(x*.135-y*.34-z)*52)*AA)
def frame(i,ln):
 d0,ps=ln.split('|')
 shape,mat,sx,sz=d0.split();sx=float(sx);sz=float(sz)
 base,metal=MATS[mat]; color=shade(base,.80)
 im=Image.new('RGBA',(A,A)); shadow=Image.new('RGBA',(A,A)); shd=ImageDraw.Draw(shadow)
 shd.ellipse((13*AA,59*AA,63*AA,67*AA),fill=(4,9,13,135))
 im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(AA*1.5)))
 d=ImageDraw.Draw(im)
 def poly(p,c):
  d.polygon([proj(v) for v in p],fill=c)
 def mesh(pts,y,thick,pal):
  f=[(x,y,z) for x,z in pts]; b=[(x,y+thick,z) for x,z in pts]
  for j,k in ((j,(j+1)%len(f)) for j in range(len(f))):
   a,b0=f[j],f[k]
   if a[0]>b0[0] or a[2]<b0[2]:poly([a,b0,b[k],b[j]],shade(pal,.82 if a[2]<b0[2] else 1.31))
  poly(f,pal)
 for w,z,h,pal,yy,depth in ((.49,.005,.09,shade(base,.68),-.13,.31),(.425,.09,.068,shade(base,.99),-.11,.24)):
  w*=sx;mesh([(-w,z),(w,z),(w,z+h),(-w,z+h)],yy,depth,pal)
 y=-.112
 contour=[(x*.365*sx,.154+z*.84*sz) for x,z in HEAD[shape]]
 mesh(contour,y,.17+(i%3)*.018,color)
 rim=[(x*.91,.17+(z-.154)*.965) for x,z in contour]
 poly([(x,y-.008,z) for x,z in rim],shade(base,1.24))
 mid=[(x*.83,.19+(z-.154)*.914) for x,z in contour]
 poly([(x,y-.012,z) for x,z in mid],base)
 # Grain stays in the face of the stone.
 mask=Image.new('1',(A,A));ImageDraw.Draw(mask).polygon([proj((x,y-.012,z)) for x,z in mid],fill=1)
 rng=random.Random(92071+i)
 for _ in range(400):
  x,y0=rng.randrange(28,A-24),rng.randrange(19,A-35)
  if mask.getpixel((x,y0)):
   g=rng.choice((.89,.94,1.08,1.15))
   d.line((x,y0,x+rng.randrange(1,4),y0),fill=shade(base,g),width=1)
 def on(t):
  x,z=map(int,t);return ((x-4.5)*.047*sx,y-.019,.27+(8.5-z)*.058*sz)
 for seg in ps.split(';'):
  pts=[proj(on(t)) for t in seg.split()]
  if len(pts)<2:continue
  d.line([(x,y+AA*1.1) for x,y in pts],fill=shade(base,.37),width=AA*3,joint='curve')
  d.line(pts,fill=shade(metal,.91),width=AA*2,joint='curve')
  d.line([(x,y-AA*.42) for x,y in pts],fill=shade(metal,1.02),width=AA//2,joint='curve')
 return im.resize((S,S),Image.Resampling.LANCZOS)
tiles=[frame(i,s) for i,s in enumerate(LINES)]
assert len({hashlib.sha256(im.tobytes()).hexdigest() for im in tiles})==59
atlas=Image.new('RGBA',(COL*S,COL*S))
for i,im in enumerate(tiles):atlas.paste(im,(i%COL*S,i//COL*S))
atlas.save(D/'markers.webp',quality=88,method=6)
ids={x['id']:i for i,x in enumerate(CARDS)}
(D/'markers.json').write_text(json.dumps([dict(index=i,id=c['id'],name=c['name'],profile=LINES[i].split('|')[0].strip(),motif=LINES[i].split('|')[1].strip()) for i,c in enumerate(CARDS)],ensure_ascii=False,indent=2)+'\n')
if '--board' in sys.argv:
 font=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
 b=Image.new('RGB',(960,1320),'#131e2b');d=ImageDraw.Draw(b)
 d.text((20,17),'ARENA FORGE PRO  /  59 MİNYON MEZAR TAŞI',font=font(26),fill='#e8f2f9')
 for i,(c,im) in enumerate(zip(CARDS,tiles)):
  col,row=i%6,i//6; x,y=col*160,52+row*126
  d.rounded_rectangle((x+4,y+5,x+156,y+122),radius=6,fill='#223044')
  im=im.resize((95,95),Image.Resampling.LANCZOS)
  b.paste(im,(x+32,y+6),im)
  label=c['name']
  d.text((x+80,y+102),label,font=font(11),anchor='ma',fill='#e0e9f2')
 b.save(D/'Arena_59_Mezar_Tasi.jpg',quality=90,optimize=True)
