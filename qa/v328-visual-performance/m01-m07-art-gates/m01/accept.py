from pathlib import Path
from xml.etree import ElementTree as ET
import json,sys,math
from PIL import Image
P=Path(__file__).parent
g=json.loads((P/'guide.json').read_text())
a=g['anchors_px']
r=ET.parse(P/'registration.svg').getroot()
nodes={e.get('id'):e for e in r.iter() if e.get('id')}
for v in g['view_labels']:
 group=nodes[v]
 assert [(e.get('data-anchor'),[float(e.get('cx')),float(e.get('cy'))]) for e in group.iter() if e.get('data-anchor')]==list(a.items())
 assert [e.get('id') for e in group.iter() if (e.get('id') or '').startswith(v+'-')]==[v+'-'+l for l in g['layers_back_to_front']]
for k,(x,y) in a.items():
 nx,ny=g['anchors_normalized'][k]
 assert [123+nx*256,226+ny*256]==[x,y]
 assert [123-nx*256,226+ny*256]==[246-x,y]
if len(sys.argv)==1:
 print('Rehber ankraj ve katman sırası geçti. Çizim teslimi test edilmedi.')
 raise SystemExit(0)
root=Path(sys.argv[1])
gates={'head':('head','neck'),'torso-underlap':('neck','pelvis','Lshoulder','Rshoulder'),'near-shoulder':('Lshoulder',),'far-shoulder':('Rshoulder',)}
sheet=json.loads((root/'registration.json').read_text())
for label in g['view_labels']:
 combined=None
 for layer in g['layers_back_to_front']:
  im=Image.open(root/label/(layer+'.png'))
  assert im.format=='PNG' and im.mode=='RGBA' and im.size==(256,256),(label,layer,'PNG/RGBA/256x256')
  alpha=im.getchannel('A')
  assert 0<sum(i>=128 for i in alpha.get_flattened_data())<256**2,(label,layer,'empty/opaque canvas')
  for marker in gates[layer]:
   x,y=a[marker]; x,y=int(x),int(y)
   assert alpha.crop((x-3,y-3,x+4,y+4)).getextrema()[1]>=128,(label,layer,marker,'detached plate')
  combined=im.copy() if combined is None else Image.alpha_composite(combined,im)
 for key in ('swordGrip','swordTip','shieldGrip','Lfoot','Rfoot'):
  assert math.dist(sheet[label][key],a[key])<=1,(label,key,'anchor drift')
 # Artist must preserve alpha and identity; machine validates only registration.
print('Katman kayıt testi geçti; yüzün okunurluğu, gizli parçaların özgün çizimi ve oyun kabulü henüz onaylanmadı.')
