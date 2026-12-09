#!/usr/bin/env python3
import hashlib,json
from pathlib import Path
from PIL import Image,ImageChops,ImageDraw
p=Path(__file__).resolve().parent
load=lambda f:json.loads((p/f).read_text())
digest=lambda x:hashlib.sha256(x).hexdigest()
result=[]
contact=Image.new('RGB',(720,407),'#141923');d=ImageDraw.Draw(contact)
for i,w in enumerate((740,800)):
 base,new=load(f'base-{w}.json'),load(f'test-{w}.json')
 assert (p/f'base-{w}.exit').read_text().strip()=='1'
 assert (p/f'test-{w}.exit').read_text().strip()=='0'
 assert 'unneeded right-half RGBA readback' in (p/f'base-{w}.log').read_text()
 assert base['meshes']==new['meshes'] and not base['errors'] and not new['errors']
 m=lambda a:sum(x[-1] for x in a['reads'])
 assert m(new)*2==m(base)
 layout=[];state=[]
 for j,label in enumerate(('once','sonra')):
  stem=p/'visual-pair'/f'{label}-{w}'
  assert stem.with_suffix('.exit').read_text().strip()=='0'
  img=Image.open(stem.with_suffix('.png')).convert('RGB')
  x,y=6+j*360,22+i*202
  contact.paste(img,(x,y))
  d.text((x, y-16),f'{w}×360  '+('Önce' if not j else 'Sonra'),fill='white')
  layout.append(img)
  state.append(json.loads(stem.with_suffix('.json').read_text())['frame'])
 assert ImageChops.difference(*layout).getbbox() is None and state[0]==state[1]
 result.append(dict(viewport=[w,360],before_sha256=base['sha256'],after_sha256=new['sha256'],
                    identical_meshes=len(new['meshes']),mesh_snapshot_sha256=digest(json.dumps(new['meshes'],sort_keys=True).encode()),
                    rgba_readback_bytes_before=m(base),rgba_readback_bytes_after=m(new),page_errors=0,
                    comparison_size=list(layout[0].size),rgb_pixels_changed=0,
                    compared_battle_crop_sha256=digest(layout[0].tobytes()),controlled_frame=state[0]))
(p/'SONUC.json').write_text(json.dumps(result,indent=2)+'\n')
contact.save(p/'ONCE-SONRA.webp',lossless=True,method=6)
for r in result:print(r['viewport'],r['identical_meshes'],r['rgba_readback_bytes_before'],r['rgba_readback_bytes_after'],r['rgb_pixels_changed'])
