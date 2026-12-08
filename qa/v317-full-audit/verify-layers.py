from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
cases=[]
for root,frames,mid in [('final-layer',28,13),('mirror-layer',15,7)]:
 old,new=(Path(root+'-old'),Path(root+'-new'))
 a,b=(json.loads((p/'RESULTS.json').read_text()) for p in (old,new))
 assert len(a)==len(b)==4
 for x,y in zip(a,b):
  assert (x['mode'],x['type'])==(y['mode'],y['type'])
  assert len(x['seq'])==len(y['seq'])==frames+5
  for z,w in zip(x['seq'],y['seq']):
   assert not z['err'] and not w['err'] and x['mode']==z['mode']==w['mode']
   for i,j in zip(z['positions'],w['positions']):
    assert all(i[k]==j[k] for k in ('hp','x','lane','kind','custom','hurt','flash'))
    assert abs(i['vis']['px']-j['vis']['px'])<1e-7
   assert z['positions'][0]['x']==w['positions'][0]['x']==.5 and z['positions'][0]['kind']=='af37_tas_devi'
   assert z['positions'][1]['custom'] and not z['positions'][1]['kind']
  o=[v['renderOrder'] for v in x['seq'][:frames]];n=[v['renderOrder'] for v in y['seq'][:frames]]
  p=[i for i,(i1,i2) in enumerate(zip(o,n)) if i1!=i2]
  if (x['mode'],x['type'])==('gl','front'):
   assert p and max(p)-min(p)+1==len(p), (root,p)
   assert all(o[i]==['canvas','webgl'] and n[i]==['webgl','canvas'] for i in p), (root,p)
   assert mid in p and 0 not in p and frames-1 not in p,(root,p)
  else:assert not p
  cases.append({'fixture':root,'mode':x['mode'],'case':x['type'],'frames':frames,'reordered':p,'mid_old':o[mid],'mid_new':n[mid],'hp_levels_equal':True,'world_x_and_lane_equal':True,'both_sizes_equal':True})
print(json.dumps(cases,indent=2))
fig=Image.new('RGB',(736,1152),'#14212c')
d=ImageDraw.Draw(fig);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
for r,(root,frame,center) in enumerate([('final-layer',13,370),('mirror-layer',7,400)]):
 for j,typ in enumerate(('front','back')):
  for i,label in enumerate(('old','new')):
   m=Image.open(Path(f'{root}-{label}')/f'gl-{typ}-{frame}.png')
   p=(i*368,(r*2+j)*288+23)
   t='Ön' if j==0 else 'Arka'
   d.text((p[0]+6,p[1]-21),('Eski' if i==0 else 'Aday')+f' / {t} koridor / {center*2} px',font=f,fill='white')
   m=m.crop((center-110,10 if r==0 else 53,center+110,170 if r==0 else 213)).resize((362,263))
   fig.paste(m,p)
fig.save('DEV-KATMAN-KONTROL.webp',quality=78,method=6)
