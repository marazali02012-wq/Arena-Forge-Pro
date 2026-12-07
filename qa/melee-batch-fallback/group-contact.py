import json
from PIL import Image,ImageDraw
from pathlib import Path
ids={'af37_alev_muhafizi':'Alev Muhafızı','af37_altin_muhafiz':'Altın Muhafız','af37_kizil_duellocu':'Kızıl Düellocu','af37_kristal_golem':'Kristal Golem'}
can=Image.new('RGB',(1000,4*206),'#243040');plot=ImageDraw.Draw(can)
for i,(id,name) in enumerate(ids.items()):
 y=i*206
 plot.text((8,y+4),name,fill='white')
 for j,team in enumerate(('ally','enemy')):
  for k,(variant,label) in enumerate((('base','Önce'),('new','Sonra'))):
   row=y+25+k*90; left=12+j*490
   plot.text((left,row+3),('Mavi' if j==0 else 'Kırmızı')+' '+label,fill='white')
   for c,tick in enumerate((3,6,9,16,24,32)):
    p=Path(f'group-{variant}-view')/f'{id}-{team}-{tick}'
    xy=json.loads(p.with_suffix('.json').read_text())
    if not xy:continue
    im=Image.open(p.with_suffix('.png')).convert('RGB')
    sx,sy=im.width/740,im.height/360
    x,yy=xy['x']*sx,xy['y']*sy
    half=max(32,.57*xy['px'])
    f=im.crop((int(x-half*sx),int(yy-(half*1.7)*sy),int(x+half*sx),int(yy+5*sy))).resize((70,68),Image.Resampling.LANCZOS)
    can.paste(f,(left+c*78,row+20))
can.save('group-contact.webp',quality=91)
