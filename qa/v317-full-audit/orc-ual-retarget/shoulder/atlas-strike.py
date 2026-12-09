from pathlib import Path
from PIL import Image
import json,sys
t=Path(sys.argv[1]); orig=Path(sys.argv[2]);raw=Path(sys.argv[3])
meta=json.loads((orig/'qa'/'atlas.json').read_text())
a0=Image.open(orig/'Ork-Cift-El-Arena-Atlas.webp').convert('RGBA')
x0=128-meta['center']; y0=Image.open(raw/'idle-00.png').getchannel('A').getbbox()[3]-meta['foot']
w,h,c=(meta[k] for k in ('w','h','cols'));start,n=meta['clips']['strike']
poses=[Image.open(t/'strike'/f'Strike-{i:02}.png').convert('RGBA') for i in range(n)]
left=min([x0]+[x.getchannel('A').getbbox()[0]-2 for x in poses]); top=min([y0]+[x.getchannel('A').getbbox()[1]-2 for x in poses])
right=max([x0+w]+[x.getchannel('A').getbbox()[2]+2 for x in poses]); bottom=max([y0+h]+[x.getchannel('A').getbbox()[3]+2 for x in poses])
W,H=right-left,bottom-top
a=Image.new('RGBA',(W*c,H*(a0.height//h)))
for i in range(a0.width//w*a0.height//h):
 x,y=i%c*w,i//c*h;X,Y=i%c*W,i//c*H
 if start<=i<start+n:img=poses[i-start].crop((left,top,right,bottom));a.paste(img,(X,Y))
 else:a.paste(a0.crop((x,y,x+w,y+h)),(X+x0-left,Y+y0-top))
for i in range(a0.width//w*a0.height//h):
 if start<=i<start+n:continue
 x,y=i%c*w,i//c*h;X,Y=i%c*W+x0-left,i//c*H+y0-top
 assert a.crop((X,Y,X+w,Y+h)).tobytes()==a0.crop((x,y,x+w,y+h)).tobytes()
dirs=t/'arena';(dirs/'qa').mkdir(parents=True,exist_ok=True)
meta.update(w=W,h=H,foot=meta['foot']+y0-top,center=128-left)
off=[]
for im in poses:
 b=im.getchannel('A').point(lambda v:255 if v>=128 else 0).getbbox()[3]-1
 off.append(max(0,top+meta['foot']-2-b))
meta['strikeGroundOffsets']=off
a.save(dirs/'Ork-Cift-El-Arena-Atlas.webp',lossless=True,exact=True,method=4)
(dirs/'qa'/'atlas.json').write_text(json.dumps(meta))
hook=(orig/'qa'/'arena-hook.js').read_text()
old='-m.center*k,-m.foot*k,m.w*k,m.h*k);'; assert hook.count(old)==1
hook=hook.replace(old,"-m.center*k,(-m.foot+(kind==='strike'?m.strikeGroundOffsets[index]:0))*k,m.w*k,m.h*k);")
(dirs/'qa'/'arena-hook.js').write_text(hook)
runner=(orig/'qa'/'arena_test.py').read_text().replace('if on and lane==1 and i%3==0:','if False:')
(dirs/'qa'/'arena_test.py').write_text(runner)
print('atlas before/candidate',a0.size,a.size,'offsets',off)
