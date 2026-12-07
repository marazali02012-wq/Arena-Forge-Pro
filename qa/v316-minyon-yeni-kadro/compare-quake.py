import json, sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
a,b=map(Path,sys.argv[1:3])
old,new=[json.loads((p/'quake.json').read_text()) for p in (a,b)]
assert len(old)==len(new)==6
compare=('phase','enemyStun','effects','quake','t','hp','enemyHp','x','enemyX','facing','hits')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
canvas=Image.new('RGB',(810,335),'#17232d'); draw=ImageDraw.Draw(canvas)
data=[]
for i,(v,w) in enumerate(zip(old,new)):
 assert (v['w'],v['team'],v['lane'],v['images'])==(w['w'],w['team'],w['lane'],w['images'])
 assert len(v['trace'])==len(w['trace'])==68
 for j,(p,q) in enumerate(zip(v['trace'],w['trace'])):
  assert p['kind']=='af37_tas_devi' and q['kind']=='af317_tas_body_candidate' and not q['err']
  assert all(p[k]==q[k] for k in compare), (i,j,{k:(p[k],q[k]) for k in compare if p[k]!=q[k]})
 for k,(folder,view) in enumerate(((a,v),(b,w))):
  h=view['trace'][view['images']['impact']]['vis']; x=round(h['x']);y=round(h['y'])
  im=Image.open(folder/f"{view['w']}-{view['lane']}-quake.png")
  crop=im.crop((x-67,y-75,x+67,y+21)).resize((132,103))
  left=4+((i%3)*2+k)*134; top=(i//3)*153+25
  canvas.paste(crop,(left,top)); draw.text((left,top-19),'V316' if not k else 'Yeni',font=font,fill='white')
  if i%3==0 and k==0: draw.text((left,top+110),f"{'Dost' if i<3 else 'Rakip'}: üç koridor, soldan sağa",font=font,fill='white')
 p=v['trace'][v['images']['impact']]
 data.append({'w':v['w'],'team':v['team'],'lane':v['lane'],'step':v['images']['impact'],'loss':10000-p['enemyHp'],'enemyX':p['enemyX'],'stunEnd':p['enemyStun'],'effect':p['effects'],'quake':p['quake']})
canvas.crop((0,0,810,327)).save(sys.argv[3],quality=78)
print(json.dumps(data,ensure_ascii=False,indent=2))
