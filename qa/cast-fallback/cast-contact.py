import json
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
n=int(sys.argv[1])
all_ids={'af37_alev_silahcisi':'Alev Silahçısı','af37_ates_buyucusu':'Ateş Büyücüsü','af37_golge_buyucusu':'Gece Büyücüsü','af37_isik_sifacisi':'Işık Şifacısı','af37_mavi_buyucu':'Mavi Büyücü','af37_nekromanci':'Nekromancı','af37_ruh_cagirici':'Ruh Çağırıcı','af37_zehirci':'Zehirci','mage':'Büyücü'}
ids=dict(list(all_ids.items())[n*3:n*3+3])
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
can=Image.new('RGB',(1000,len(ids)*206),'#243040');plot=ImageDraw.Draw(can)
for i,(id,name) in enumerate(ids.items()):
 y=i*206
 plot.text((8,y+4),name,fill='white',font=font)
 for j,team in enumerate(('ally','enemy')):
  for k,(variant,label) in enumerate((('base','Önce'),('new','Sonra'))):
   row=y+25+k*90; left=12+j*490
   plot.text((left,row+3),('Mavi' if j==0 else 'Kırmızı')+' '+label,fill='white',font=font)
   for c,tick in enumerate((3,6,9,16,24,32)):
    p=Path(f'cast-{variant}-view')/f'{id}-{team}-{tick}'
    xy=json.loads(p.with_suffix('.json').read_text())
    if not xy:continue
    im=Image.open(p.with_suffix('.png')).convert('RGB')
    sx,sy=im.width/740,im.height/360
    x,yy=xy['x']*sx,xy['y']*sy
    half=max(32,.57*xy['px'])
    f=im.crop((int(x-half*sx),int(yy-(half*1.7)*sy),int(x+half*sx),int(yy+5*sy))).resize((70,68),Image.Resampling.LANCZOS)
    can.paste(f,(left+c*78,row+20))
can.save(f'cast-contact-{n}.webp',quality=91)
