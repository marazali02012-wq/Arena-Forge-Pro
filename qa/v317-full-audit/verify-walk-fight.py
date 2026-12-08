import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
old,new=map(Path,sys.argv[1:3])
a,b=[json.loads((p/'clip.json').read_text()) for p in (old,new)]
assert len(a)==len(b)==113
keys='phase enemyStun effects quake t hp enemyHp x enemyX facing hits'.split()
for i,(v,w) in enumerate(zip(a,b)):
 assert all(v[k]==w[k] for k in keys),(i,{k:(v[k],w[k]) for k in keys if v[k]!=w[k]})
 assert v['kind']==w['kind']=='af317_tas_body_candidate'
print(json.dumps({'frames':113,'both_final_hp':a[-1]['hp'],'both_final_enemy_hp':a[-1]['enemyHp'],'both_normal_hits':a[-1]['hits'],'same_mechanics_fields':keys},indent=2))
img=Image.new('RGB',(730,560),'#122330');d=ImageDraw.Draw(img)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for row,(folder,txt) in enumerate(((old,'Önceki 2.5D'),(new,'Ayak V4 adayı'))):
 for j,frames in enumerate([(10,15,23,30),(39,53,77,92)]):
  for col,t in enumerate(frames):
   px=col*182+2;py=(row*2+j)*140+20
   d.text((px,py-19),txt+f' · {t}',font=f,fill='white')
   im=Image.open(folder/f'{t:03}.jpg');img.paste(im.resize((180,116)),(px,py))
img.save('YURUYUS-V4-SAHNE.webp',quality=78,method=6)
