import json
from PIL import Image,ImageDraw
from pathlib import Path
dirs={'Önce':Path('tank-base-final'),'Sonra':Path('tank-clear-QA')}
data={v:json.loads((p/'results.json').read_text()) for v,p in dirs.items()}
dst=Image.new('RGB',(900,436),'#26323d');d=ImageDraw.Draw(dst)
for ti,team in enumerate(('ally','enemy')):
 traces={v:next(r['trace'] for r in data[v] if f'740-{team}-1'==r['label']) for v in dirs}
 frames=[i for i,z in enumerate(traces['Sonra']) if i%3==0 and i<85 and z['paint'] and z['vis']]
 if len(frames)>8:frames=frames[:4]+frames[-4:]
 assert len(frames)>=3
 for row,(v,trace) in enumerate(traces.items()):
  d.text((4,ti*218+row*109+3),('Mavi' if team=='ally' else 'Kırmızı')+' '+v,fill='white')
  for j,ii in enumerate(frames):
   im=Image.open(dirs[v]/'motion'/team/f'{ii:04d}.jpg').convert('RGB')
   z=trace[ii]['vis'];sx=im.width/740;sy=im.height/360;x=z['x']*sx;y=z['y']*sy
   im=im.crop((int(x-37*sx),int(y-64*sy),int(x+37*sx),int(y+3*sy))).resize((99,89))
   dst.paste(im,(j*109+4,ti*218+row*109+18))
dst.save('tank-clear-contact.webp',quality=91)
