from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
runs={'arena':('trial','Arena'),'flag':('wave','Bayrak Savaşı'),'boss':('wave','Kolosus (solo)'),'echo':('wave','Yankı İstilası'),'tower':('pve','Doruk Kulesi'),'campaign':('pve','Hikâye Seferi'),'sky':('pve','Gökyüzü Adaları'),'dark':('portals','Karanlık Geçit'),'secret':('portals','Gizli Bölge')}
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
for low in (False,True):
 b=Image.new('RGB',(1200,732),'#141a26');d=ImageDraw.Draw(b)
 d.text((18,11),'ARENA FORGE PRO  ·  DOKUZ YEREL MAÇ SONUCU  ·  '+('740×360 DÜŞÜK' if low else '800×360 NORMAL'),font=title,fill='#f1f6fc')
 for i,(k,(native,name)) in enumerate(runs.items()):
  base=(('low-side' if k in {'flag','boss','echo','secret'} else 'low-main') if low else native)
  im=Image.open(Path(base)/(k+'-end.jpg')).convert('RGB');im.thumbnail((384,185),Image.Resampling.LANCZOS)
  x=(i%3)*400+8;y=(i//3)*226+48
  d.rounded_rectangle((x,y,x+383,y+218),8,fill='#202b3d')
  d.text((x+10,y+6),name,font=font,fill='#f1f6fc')
  b.paste(im,(x+(384-im.width)//2,y+32))
 b.save(('LOW' if low else 'NORMAL')+'.webp',quality=84,method=6)
