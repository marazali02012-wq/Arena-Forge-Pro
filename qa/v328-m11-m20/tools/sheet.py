import sys,glob,os
from PIL import Image,ImageDraw
src,dst,m=sys.argv[1],sys.argv[2],sys.argv[3]
fs=sorted(glob.glob(f'{src}/{m}-z*.png'))
def st(f):return f.rsplit('-',1)[1][:-4]
non=[f for f in fs if st(f)!='idle'];idle=[f for f in fs if st(f)=='idle']
groups={'act':non[:30],'idle':idle[::max(1,len(idle)//12)][:12]}
ims={f:Image.open(f) for f in fs}
box=None
for f in fs:
  b=ims[f].getbbox()
  if b: box=b if not box else (min(box[0],b[0]),min(box[1],b[1]),max(box[2],b[2]),max(box[3],b[3]))
box=(max(0,box[0]-4),max(0,box[1]-4),min(240,box[2]+4),min(210,box[3]+4))
S=2;w=(box[2]-box[0])*S;h=(box[3]-box[1])*S+14
for g,L in groups.items():
  if not L:continue
  cols=6 if g=='act' else 6;rows=(len(L)+cols-1)//cols
  out=Image.new('RGB',(cols*w,rows*h),(118,108,92));d=ImageDraw.Draw(out)
  for i,f in enumerate(L):
    x,y=(i%cols)*w,(i//cols)*h
    im=ims[f].crop(box).resize((w,h-14),Image.LANCZOS)
    out.paste(im,(x,y+14),im);d.text((x+3,y+1),os.path.basename(f).split('-',1)[1][:-4],fill=(255,255,255))
    d.rectangle([x,y,x+w-1,y+h-1],outline=(70,60,50))
  out.save(f'{dst}/{m}-{g}.png')
print(m,box)
