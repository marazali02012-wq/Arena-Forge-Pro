import json
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
old,new=map(Path,sys.argv[1:3])
a,b=[json.loads((p/'clip.json').read_text()) for p in (old,new)]
assert len(a)==len(b)==113
keys='phase enemyStun effects quake t hp enemyHp x enemyX facing hits'.split()
for i,(v,w) in enumerate(zip(a,b)):
 assert all(v[k]==w[k] for k in keys),(i,{k:(v[k],w[k]) for k in keys if v[k]!=w[k]})
 assert v['kind']==w['kind']=='af37_tas_devi'
 assert w['hurt']<=v['hurt']+1e-9
changed=[i for i,(v,w) in enumerate(zip(a,b)) if v["hurt"]>w["hurt"]+1e-7];assert changed
print(json.dumps({'frames':113,'hurt_changed_frames':changed,'old_max':max(v['hurt'] for v in a),'candidate_max':max(v['hurt'] for v in b),'both_final_hp':a[-1]['hp'],'both_final_enemy_hp':a[-1]['enemyHp'],'both_normal_hits':a[-1]['hits'],'same_mechanics_fields':keys},indent=2))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16);im=Image.new('RGB',(820,440),'#14212c');d=ImageDraw.Draw(im)
for j,(folder,results) in enumerate(zip((old,new),(a,b))):
 for k,t in enumerate((53,92,93)):
  pos=results[t]['vis'];x=round(pos['x']);y=round(pos['y'])
  f0=Image.open(folder/f'{t:03}.jpg')
  im.paste(f0.crop((x-64,y-100,x+70,y+12)).resize((269,180)),(k*273,j*220+27))
  d.text((k*273+5,j*220+5),('Önce' if j==0 else 'Aday')+' / '+str(t),fill='white',font=f)
im.save('DARBE-SAHNE-KANITI.webp',quality=81,method=6)

