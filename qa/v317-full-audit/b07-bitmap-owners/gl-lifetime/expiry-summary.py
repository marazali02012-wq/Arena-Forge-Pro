#!/usr/bin/env python3
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
p=Path(__file__).parent
load=lambda f:json.loads((p/f).read_text())
old=load(Path('expiry-base-740/software-result.json'));expected=(p/'sha.txt').read_text().strip()
assert (p/'expiry-base-740.exit').read_text().strip()=='1'
assert 'idle menu still retains WebGL rig resources' in (p/'expiry-base-740.log').read_text()
assert old['idle']['gl_kinds']['ctx'] and len(old['idle']['gl_kinds']['kinds'])>0 and not old['errors']
before={'sha256':old['sha256'],'width':740,'idle_rig_count':len(old['idle']['gl_kinds']['kinds']),
        'idle_rig_buffer_bytes':old['idle']['gl_kinds']['bufferBytes']}
def cs(z,k):
 calls=z['gl_calls'];return sum(v['calls'] for n,v in calls.items() if n.split('.')[1]==k)
data=[]
im=Image.new('RGB',(740,200),'#131822');g=ImageDraw.Draw(im);font=ImageFont.truetype('DejaVuSans.ttf',12)
for i,w in enumerate((740,800)):
 k=f'expiry-fixed-{w}'
 assert (p/(k+'.exit')).read_text().strip()=='0'
 o=load(Path(k,'software-result.json'))
 assert o['sha256']==expected and not o['errors'] and len(o['rows'])==3
 t1,t2,t3=o['rows']; idle=o['idle']
 a,b,c,n=[z['gl_kinds'] for z in (t1['menu'],t2['menu'],idle,t3['live'])]
 assert a['ctx'] and b['ctx'] and c['ctx'] and n['ctx']
 assert a['generation']==b['generation']==c['generation']==n['generation']
 assert a['kinds'] and set(a['kinds']).issubset(b['kinds']) and not c['kinds'] and n['kinds']
 assert a['drawCalls']>12 and b['drawCalls']>12 and n['drawCalls']>12
 assert cs(t2['menu'],'deleteTexture')==0 and cs(idle,'deleteTexture')==len(b['kinds'])
 assert cs(idle,'deleteBuffer')==2*len(b['kinds']) and c['bufferBytes']==0
 assert cs(t3['live'],'createTexture')>cs(t2['menu'],'createTexture')
 data.append({'width':w,'height':360,'sha256':expected,'quick_rig_count':len(a['kinds']),
              'quick_rig_count_after_second':len(b['kinds']),'idle_rig_count':len(c['kinds']),
              'cold_rig_count':len(n['kinds']),'idle_deleted_textures':cs(idle,'deleteTexture'),
              'idle_deleted_mesh_buffers':cs(idle,'deleteBuffer'),'generation_unchanged':True,
              'draw_calls_after_cold_reentry':n['drawCalls'],'drags':[x['drags'] for x in o['rows']]})
 pic=Image.open(p/k/'software-match-3.png').convert('RGB');pic.thumbnail((365,178))
 im.paste(pic,(4+i*369,21));g.text((4+i*369,4),f'{w}×360 · Boşta temizlikten sonra yeniden giriş',fill='white',font=font)
(p/'EXPIRY-SONUC.json').write_text(json.dumps({'before':before,'after':data,'software_gl_test_only':True},indent=2)+'\n')
im.save(p/'EXPIRY.webp',quality=76,method=6)
print(before,data)
