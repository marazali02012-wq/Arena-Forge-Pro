"""V328 Ajan 2 - M19 Buz Muhafizi: ice sword moved to a rigid overlay layer.

Visual only. Input: approved R4 HTML (c4170a64...). The private HTML is never
committed; this script rebuilds the candidate from it on the machine that has it.
- Sword blade, grip and pommel pixels move from the atlas left half to the empty
  right half and become a rigid "box" weapon item (100% weapon bone) -> no more
  stretched "curtain" blade or holes during special/attack.
- The body under the old blade is repainted (neighbour diffusion + light pleat
  shading) only inside the body outline; outside it becomes transparent.
- Rig attack style slash -> thrust (keyframes only; a long sword at the slash
  follow-through angle went ~20 px below the ground line).
No stat, hitbox, damage, timing or AI edit. Seeded bot battles at 800/740 with
draw-RNG isolation give identical state/x/hp records, events and death times.
Usage: python3 m19_blade_layer.py IN.html OUT.html  (built with numpy 2.5.3, Pillow 13.0.0; other versions may change the WebP bytes)
"""
import sys,re,io,json,base64,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
OUT='81c1745809988028e9fb090df9aa7435451b612b5995aa3e39c4c9aa717ac5df'
KEY=b'"unit.atlas.af37_buz_muhafizi":"data:image/webp;base64,'
RIG_A=b'"w":[{"h":"L","t":"sword","p":[[60,150],[82,160],[192,208]],"r":8}],"body":"biped","ar":12,"lr":13'
ATK_A=b'"af37_buz_muhafizi":{"f":1,"atk":"slash",'
ATK_B=b'"af37_buz_muhafizi":{"f":1,"atk":"thrust",'

def build_atlas(img):
  A=np.array(img.convert('RGBA'))
  L=A[:,:256].astype(np.float32); r,g,b,a=[L[...,i] for i in range(4)]
  yc,xc=np.mgrid[0:256,0:256]+.5
  def segd(p,q):
    p=np.array(p,float);q=np.array(q,float);d=q-p;t=np.clip(((xc-p[0])*d[0]+(yc-p[1])*d[1])/(d@d),0,1)
    return np.hypot(xc-(p[0]+t*d[0]),yc-(p[1]+t*d[1]))
  P=[(57,147),(82,160),(100,167),(196,208)]
  D=np.minimum.reduce([segd(P[i],P[i+1]) for i in range(len(P)-1)])
  yy,xx=np.mgrid[0:256,0:256]
  cyan=(b>r+35)&(g>r+15)&(b>110)&(a>20)
  def hull(pts):
    pts=sorted(set(map(tuple,pts)))
    def cr(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
      while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
      lo.append(p)
    for p in reversed(pts):
      while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
      up.append(p)
    return lo[:-1]+up[:-1]
  def poly_mask(poly):
    im=Image.new('L',(256,256),0);ImageDraw.Draw(im).polygon([(x+.5,y+.5) for x,y in poly],fill=255);return np.array(im)>0
  grow=lambda m,n:np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2*n+1)))>0
  bl=cyan&(xx>=101)&(D<16); mb=poly_mask(hull(np.stack([xx[bl],yy[bl]],1)))
  pm=cyan&(xx<74)&(D<13); pm=poly_mask(hull(np.stack([xx[pm],yy[pm]],1)))
  gp=(D<4.5)&(xx>=70)&(xx<=104)&(a>20)
  M=grow(mb|pm,1)|gp
  BODY=poly_mask([(92,160),(110,152),(150,150),(168,160),(170,178),(176,200),(182,210),(150,206),(140,210),(122,212),(100,205),(90,185)])
  over=np.zeros((256,256,4),np.uint8); over[M]=A[:,:256][M]
  known=~M; rgb=L[...,:3]*(a[...,None]/255); al=a/255.0
  cur_rgb=np.where(known[...,None],rgb,0.); cur_a=np.where(known,al,0.); have=known.copy()
  N=[(dy,dx) for dy in(-1,0,1) for dx in(-1,0,1) if dy or dx]
  for _ in range(400):
    pr=np.pad(cur_rgb,((1,1),(1,1),(0,0)),mode='edge');pa=np.pad(cur_a,1,mode='edge');ph=np.pad(have.astype(np.float32),1,mode='edge')
    sr=sum(pr[1+dy:257+dy,1+dx:257+dx]*ph[1+dy:257+dy,1+dx:257+dx,None] for dy,dx in N)
    sa=sum(pa[1+dy:257+dy,1+dx:257+dx]*ph[1+dy:257+dy,1+dx:257+dx] for dy,dx in N)
    sh=sum(ph[1+dy:257+dy,1+dx:257+dx] for dy,dx in N)
    upd=M&(sh>0)
    cur_rgb=np.where(upd[...,None],sr/np.maximum(sh,1e-6)[...,None],cur_rgb)
    cur_a=np.where(upd,sa/np.maximum(sh,1e-6),cur_a); have=have|upd
  na=np.where(M,((cur_a>.5)&BODY).astype(np.float32),al)
  col=np.where(M[...,None],cur_rgb/np.maximum(cur_a,1e-3)[...,None],L[...,:3])
  noise=np.random.default_rng(19).normal(0,6,(256,256,1))
  fold=(0.92+0.08*np.sin(xx*0.85+yy*0.22))*(1.08-0.30*np.clip((yy-165)/40,0,1))
  col=np.where(M[...,None],col*fold[...,None]+noise,col)
  newL=np.dstack([np.clip(col,0,255),np.where(M,na*255,a)]).astype(np.uint8)
  newL[grow(mb|pm,3)&~M&~BODY]=0
  newL[newL[...,3]==0]=0
  out=np.zeros_like(A); out[:,:256]=newL; out[:,256:]=over
  ys,xs=np.nonzero(over[...,3]); box=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1]
  return Image.fromarray(out,'RGBA'),box

def patch(d):
  assert hashlib.sha256(d).hexdigest()==BASE,'input is not approved R4 c4170a64'
  assert d.count(KEY)==1 and d.count(RIG_A)==1 and d.count(ATK_A)==1
  i=d.index(KEY)+len(KEY);e=d.index(b'"',i)
  atlas,box=build_atlas(Image.open(io.BytesIO(base64.b64decode(d[i:e]))))
  assert box==[57,142,198,210],box
  buf=io.BytesIO();atlas.save(buf,'WEBP',quality=92,method=6,alpha_quality=100)
  d=d[:i]+base64.b64encode(buf.getvalue())+d[e:]
  ps=d.index(b"s.text='")+8;pe=d.index(b"'",ps);pack=d[ps:pe].decode()
  no={}
  for m in re.finditer(r'"([^"]+)":"(data:image/[a-z+]+;base64,[A-Za-z0-9+/=]*)"',pack):
    s0=m.start()+len(m.group(1))+4;no[m.group(1)]=[s0,s0+len(m.group(2))]
  t0=d.index(b'packOffsets={')+len(b'packOffsets=');t1=d.index(b'},packCache',t0)+1
  assert set(json.loads(d[t0:t1]))==set(no)
  d=d[:t0]+json.dumps(no,separators=(',',':'),ensure_ascii=False).encode()+d[t1:]
  d=d.replace(RIG_A,('"w":[{"h":"L","t":"sword","p":[[60,150],[82,160],[192,208]],"r":8,"box":%s}],"body":"biped","ar":12,"lr":13'%json.dumps(box,separators=(',',':'))).encode())
  d=d.replace(ATK_A,ATK_B)
  return d

if __name__=='__main__':
  out=patch(open(sys.argv[1],'rb').read())
  h=hashlib.sha256(out).hexdigest()
  open(sys.argv[2],'wb').write(out)
  print(h,'OK' if h==OUT else 'HASH MISMATCH (library versions differ?)')
  sys.exit(0 if h==OUT else 1)
