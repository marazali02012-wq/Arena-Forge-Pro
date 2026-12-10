import json,sys,hashlib,collections
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
B=Path(sys.argv[1]); C=Path(sys.argv[2]); O=Path(sys.argv[3]);O.mkdir(exist_ok=True)
L,R=[json.loads((p/'trace.json').read_text()) for p in (B,C)]
assert L['sha']=='fdba4d5f0c1fe1bcce6b73977f3d9c0df3a53b1dade51bbe05825df57c713fa6' and R['sha']=='ece79020c467a7c14faac5a2960be84acb901b1663ea4c25078955b2ffd1f87d'
ll={a['key']:a for a in L['runs']};rr={a['key']:a for a in R['runs']};assert ll.keys()==rr.keys() and len(ll)==8
fields='t stones alive hp xs phase jaw captive pulls travel targetDead offset attacks portal'.split()
def fr(t):
 assert len(t['frames'])==1
 return t['frames'][0]
def maskPose(im, f, ratios):
 arr=np.asarray(im).astype('int16'); X,Y=ratios
 y0=f['y']-f['feet']*f['scale']-f['hover']*f['px']; size=80*f['scale']; cut=(y0+size*.6)*Y
 x0=int((f['x']-size*.4)*X);x1=int((f['x']+size*.4)*X)
 yA=max(0,int(y0*Y)); yB=min(arr.shape[0],int((y0+size*.93)*Y)); row=arr[yA:yB,x0:x1];r,g,b=[row[:,:,i] for i in range(3)]
 purple=(b>g+10)&(r>g+12)&(b>r-23)&(b<180)
 yy,xx=np.nonzero(purple)
 return {'topCss':round(float((yA+np.quantile(yy,.05))/Y),2) if len(yy) else None,'lowerN':int(np.sum(yy+yA>=cut+3)), 'cutCss':round(cut/Y,2),'midGateN':int(np.sum(np.abs(yy+yA-cut)<=1))}
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
S={}
for key,a in ll.items():
 b=rr[key]; f=a['steps'];g=b['steps'];diff=[(i,k) for i,(x,y) in enumerate(zip(f,g,strict=True)) for k in fields if x[k]!=y[k]]
 drawdiff=[(i,k) for i,(x,y) in enumerate(zip(f,g,strict=True)) for k in fr(x) if k!='bridge' and fr(x)[k]!=fr(y)[k]]
 tr=[(i,fr(z)['state'],fr(z)['bridge']) for i,z in enumerate(g) if fr(z)['bridge']>0]
 assert tr and not diff and not drawdiff,(key,tr,diff[:2],drawdiff[:2])
 hits=[(i,z['hp']) for i,z in enumerate(g) if i and g[i-1]['hp']!=z['hp']]
 beg=tr[0][0]; end=tr[-1][0]; tks=[beg-2,beg-1,beg,beg+1,end,end+1]
 records=[]
 for t in tks:
  data=[Image.open(p/f'{key}-t{t:03d}.webp').convert('RGB') for p in (B,C)]
  ratios=(data[0].width/a['width'],data[0].height/360)
  m=[maskPose(im,fr(z[t]),ratios) for im,z in zip(data,(f,g))]
  records.append({'tick':t,'state':fr(g[t])['state'],'mask':m})
 S[key]={'bridge':tr,'hits':hits,'diff':diff,'drawDiff':drawdiff,'measure':records}
 if key.startswith('740-enemy-') or key.startswith('800-ally-'):
  imout=Image.new('RGB',(820,138*len(tks)),'#142034');d=ImageDraw.Draw(imout)
  for row,t in enumerate(tks):
   for j,p in enumerate((B,C)):
    im=Image.open(p/f'{key}-t{t:03d}.webp'); x=j*410;y=row*138
    fx=fr((f,g)[j][t]);d.text((x+5,y+4),f'{key} t{t} '+('STOK' if j==0 else 'K GECIS'),font=font,fill='white')
    imout.paste(im.crop((int(im.width*.22),95,int(im.width*.78),264)).resize((403,109)),(x+3,y+24))
  imout.save(O/(key+'-AB.webp'),quality=93)
(O/'SONUC.json').write_text(json.dumps(S,indent=2)+'\n')
for k,r in S.items(): print(k,r['bridge'][0],r['bridge'][-1],r['hits'][:1],[(x['tick'],x['mask'][0]['topCss'],x['mask'][1]['topCss']) for x in r['measure']])
