from pathlib import Path
from PIL import Image
import json,sys
d=Path(sys.argv[1])
a=Image.open(d/'Ork-Cift-El-Arena-Atlas.webp').convert('RGBA')
p=d/'qa/atlas.json'; m=json.loads(p.read_text())
w,h,c=(m[k] for k in ('w','h','cols')); start,n=m['clips']['strike']
offsets=[]
for i in range(start,start+n):
 x,y=i%c*w,i//c*h
 alpha=a.crop((x,y,x+w,y+h)).getchannel('A').point(lambda x:255 if x>=128 else 0)
 b=alpha.getbbox()[3]-1
 offsets.append(max(0,m['foot']-2-b))
assert offsets==[1,0,5,15,15,11,0,0],offsets
m['strikeGroundOffsets']=offsets;p.write_text(json.dumps(m))
hook=d/'qa/arena-hook.js'; s=hook.read_text()
old='-m.center*k,-m.foot*k,m.w*k,m.h*k);'
new="-m.center*k,(-m.foot+(kind==='strike'?m.strikeGroundOffsets[index]:0))*k,m.w*k,m.h*k);"
assert s.count(old)==1;hook.write_text(s.replace(old,new))
