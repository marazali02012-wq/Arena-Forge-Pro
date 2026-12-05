"""Compose genuine same-tick game frames without redrawing the effect."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys
a,b,out=map(Path,sys.argv[1:])
def rows(folder,typ):return json.loads((folder/'results.json').read_text())[typ]
brows=rows(b,'candidate')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
canvas=Image.new('RGB',(660,762),'#101623');d=ImageDraw.Draw(canvas)
d.text((12,12),'Önce • Hazır atlas',font=font,fill='#e0e5f4')
d.text((342,12),'Sonra • 3D hacim',font=font,fill='#e0e5f4')
for j,(team,row) in enumerate([('ally',0),('ally',1),('enemy',0),('enemy',1)]):
 rec=next(r for r in brows if r['label']==f'candidate-740-{team}-1')
 t=rec['trace'][-1]['events'][row]['t']
 k=next(i for i,r in enumerate(rec['trace']) if r['t']==t)+1
 y=37+j*181
 d.text((12,y),('Açık saha' if team=='ally' else 'Koyu saha')+f'  /  {row+1}. gerçek kılıç teması',font=font,fill='#b7e1e9')
 for n,(p,v) in enumerate([(a,'base'),(b,'candidate')]):
  im=Image.open(p/'motion'/v/team/f'{k:04}.png').convert('RGB')
  canvas.paste(im.resize((330,158),Image.Resampling.LANCZOS),(330*n,y+20))
canvas.save(out,'WEBP',quality=84)
