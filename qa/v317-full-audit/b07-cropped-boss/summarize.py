#!/usr/bin/env python3
import hashlib,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops
p=Path(__file__).resolve().parent
canvas=Image.new('RGB',(580,342),'#121821');draw=ImageDraw.Draw(canvas)
rows=[]
for i,w in enumerate((740,800)):
 a,b=[p/f'{x}-{w}' for x in ('base','fixed')]
 assert (p/f'base-{w}.exit').read_text().strip()=='1'
 assert (p/f'fixed-{w}.exit').read_text().strip()=='0'
 assert 'unused atlas cells read back to CPU' in (p/f'base-{w}.log').read_text()
 A,B=[json.loads((folder/'RESULT.json').read_text()) for folder in (a,b)]
 assert A['pose']==B['pose'] and not A['errors'] and not B['errors']
 s=lambda j,atlas:sum(r['readBytes'] for r in j['bosses'].values() if r['atlas']==atlas)
 n=lambda j:{k:v['norm'] for k,v in j['bosses'].items()}
 assert n(A)==n(B) and s(A,False)==s(B,False) and s(A,True)==8*s(B,True)
 assert len(B['bosses'])==12
 for m,f in enumerate(sorted(a.glob('FRAME-*.png'))):
  im,jm=[Image.open(folder/f.name).convert('RGB') for folder in (a,b)]
  assert ImageChops.difference(im,jm).getbbox() is None
  if m==0:
   for k,img in enumerate((im,jm)):
    x,y=4+k*290,22+i*170
    canvas.paste(img,(x,y))
    draw.text((x,y-17),f'{w}×360  '+('Önce' if not k else 'Sonra'),fill='white')
 rows.append({'width':w,'height':360,'old_sha256':A['sha256'],'new_sha256':B['sha256'],'same_norms_count':12,
  'identical_pixels_in_four_crops':True,'same_grounded_pose_pairs':len(B['pose']),
  'precrop_atlas_read_bytes':s(A,True),'cropped_atlas_read_bytes':s(B,True),'other_images_read_bytes':s(B,False),
  'normalization':n(B),'new_boss_samples':{k:v['sample'] for k,v in B['bosses'].items()}})
(p/'SONUC.json').write_text(json.dumps(rows,indent=2)+'\n')
canvas.save(p/'ONIZLEME.webp',quality=77,method=6)
print([(k['width'],k['same_norms_count'],k['precrop_atlas_read_bytes'],k['cropped_atlas_read_bytes']) for k in rows])
