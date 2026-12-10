from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from zipfile import ZipFile,ZIP_DEFLATED
from collections import Counter
import numpy as np,json,sys,hashlib
old=Path('evidence'); new=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(exist_ok=True)
approx=(old/'trace.json').read_text(); start=approx.index('"runs":[')+8
a={}
while start<len(approx):
 try:r,k=json.JSONDecoder().raw_decode(approx,start)
 except json.JSONDecodeError: break
 if r['width']==740:a[r['key']]=r
 if approx[k:k+1]!=',':break
 start=k+1
assert len(a)==24
cur=json.loads((new/'trace.json').read_text());assert len(cur['runs'])==26
for r in cur['runs']:
 a[r['key']]=r
assert len(a)==48
summary={}
for key,r in a.items():
 ts=r['steps']; hp=[(i,x['hp']) for i,x in enumerate(ts) if i and x['hp']!=ts[i-1]['hp']]
 sc=r['scenario']; assert r['dims'][4]=='2d' and not any(x['err'] for x in ts)
 if sc=='advance':assert hp==[(186,[3000,2975])],(key,hp)
 if sc=='hurt':assert hp==[(12,[2978,3000])],(key,hp)
 if sc=='grave':assert hp==[(12,[0,3000])] and sum(bool(x['stones']) for x in ts)==68,(key,hp)
 frames=[f for x in ts for f in x['frames']]
 route=Counter(('skin2d' if x['baked']['frame']<0 else 'baked') if x.get('baked') else 'unlabeled' for x in frames)
 assert {x['items'] for x in frames}=={0}
 summary[key]=dict(hp=hp,mode=route,grave=sum(bool(x['stones']) for x in ts))
print('cases',len(a),'ticks',sum(len(r['steps']) for r in a.values()))
print({str(v['mode']) for k,v in summary.items() if k.endswith('advance')})
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
roi={}
for w,side in ((740,'ally'),(740,'enemy'),(800,'ally'),(800,'enemy')):
 im=Image.new('RGB',(760,132*4),'#172330');d=ImageDraw.Draw(im)
 for j,(k,t,lab) in enumerate([('walk',42,'yuruyus'),('advance',174,'yaklasma'),('advance',183,'vurus oncesi'),('advance',186,'gercek hasar'),('advance',189,'siluet alcalmasi'),('advance',198,'toparlanma'),('hurt',12,'hasar alma'),('grave',24,'eski mezar')]):
  f=(new if w==800 or k=='advance' else old)/f'{w}-{side}-L1-{k}-t{t:03d}.webp'
  img=Image.open(f).convert('RGB'); x=j%2*380;y=j//2*132
  d.text((x+4,y+3),f'{w} {side} t{t:03d} | '+lab,fill='white',font=font);im.paste(img.resize((368,107)),(x+4,y+21))
  if k=='advance' and t in (183,186,189,198):
   q=np.asarray(img).astype('int16');R,G,B=[q[:,:,i] for i in range(3)];m=(B>160)&(G>70)&(R<48)&(B>G+15)
   # Horizontal mask excludes the opposing knight. Strong blue identifies the ice body, not bone pose.
   if side=='enemy':m[:,:int(img.width*.25)]=False;m[:,int(img.width*.43):]=False
   else:m[:,:int(img.width*.445)]=False;m[:,int(img.width*.657):]=False
   ys=np.nonzero(m)[0];roi[f'{w}-{side}-{t}']=None if not len(ys) else [len(ys),round(float(np.quantile(ys,.05)),1)]
 im.save(out/f'A07-STOK-{w}-{side}-POZ.webp',quality=93)
(out/'SONUC.json').write_text(json.dumps(summary,indent=2)+'\n');(out/'ROI.json').write_text(json.dumps(roi,indent=2)+'\n')
(out/'trace.json').write_text(json.dumps({'sha':cur['sha'],'runs':list(a.values())},separators=(',',':')))
P=out/'A07-buz-elementali-oyun-ici-qa.zip'
with ZipFile(P,'w',compression=ZIP_DEFLATED) as z:
 for f in ['fixture.js','run.py','run-resume.py','summarize.py']:z.write(f,f)
 for f in [*out.glob('*.webp'),*out.glob('*.json')]:z.write(f,f.name)
with ZipFile(P) as z:assert z.testzip() is None
print('roi',roi);print(P.stat().st_size,hashlib.sha256(P.read_bytes()).hexdigest())
