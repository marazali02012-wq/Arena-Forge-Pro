import sys,glob,os
from PIL import Image,ImageDraw
d,m,a,b,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
sc=int(sys.argv[6]) if len(sys.argv)>6 else 3
fs=sorted(glob.glob(f'{d}/{m}-z*.png'))
fs=[f for f in fs if a<=int(os.path.basename(f)[len(m)+2:len(m)+5])<=b]
ims=[Image.open(f).convert('RGBA') for f in fs]
bb=None
for im in ims:
  x=im.getbbox()
  if x: bb=x if bb is None else (min(bb[0],x[0]),min(bb[1],x[1]),max(bb[2],x[2]),max(bb[3],x[3]))
W,H=bb[2]-bb[0],bb[3]-bb[1]
cols=min(len(ims),8);rows=(len(ims)+cols-1)//cols
S=Image.new('RGBA',(W*cols,(H+10)*rows),(104,120,96,255));dr=ImageDraw.Draw(S)
for i,(f,im) in enumerate(zip(fs,ims)):
  c=im.crop(bb);x,y=(i%cols)*W,(i//cols)*(H+10)
  S.paste(c,(x,y+10),c);dr.text((x+1,y),os.path.basename(f)[len(m)+2:-4],fill=(255,255,255))
S=S.resize((S.width*sc,S.height*sc),Image.LANCZOS);S.save(out);print(S.size,len(ims))
