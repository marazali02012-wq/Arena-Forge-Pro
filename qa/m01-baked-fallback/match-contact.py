import json
from PIL import Image,ImageDraw
from pathlib import Path
p=Path("m01-QA");data=json.loads((p/'results.json').read_text())
teams=[t for t in ('ally','enemy') if any(f'740-{t}-1' in r['label'] for r in data['candidate'])]
dst=Image.new('RGB',(900,202*len(teams)),'#26323d'); d=ImageDraw.Draw(dst)
for ti,team in enumerate(teams):
 traces={v:next(r['trace'] for r in data[v] if f'740-{team}-1' in r['label']) for v in ('base','candidate')}
 frames=[]
 for i,z in enumerate(traces['candidate']):
  if i%3 or not z['paint'] or not z['vis'][0]:continue
  if not frames or i-frames[-1]>=3:frames.append(i)
 if len(frames)>8:frames=frames[:4]+frames[-4:]
 for row,(v,trace) in enumerate(traces.items()):
  d.text((4,ti*202+row*101+3),team+' '+v,fill='white')
  for j,ii in enumerate(frames):
   im=Image.open(p/'motion'/v/team/f'{ii:04d}.jpg').convert('RGB')
   z=trace[ii]['vis'][0]
   sx=im.width/740;sy=im.height/360; x=z['x']*sx;y=z['y']*sy
   im=im.crop((int(x-27*sx),int(y-45*sy),int(x+27*sx),int(y+4*sy))).resize((91,82))
   dst.paste(im,(j*109+4,ti*202+row*101+18))
dst.save('m01-battle-contact.webp',quality=91)
