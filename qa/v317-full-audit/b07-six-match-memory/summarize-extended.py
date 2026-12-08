#!/usr/bin/env python3
import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=Path(sys.argv[1]);d=json.loads((p/'result.json').read_text())
assert not d['page_errors'] and len(d['rows'])==25
rows=d['rows']
def val(r,k):return round(r['heap'][k]/2**20,2) if k in r['heap'] else None
def rss(r,t):return round(r['browser_processes_rss_kib'][t]/1024,2) if t in r['browser_processes_rss_kib'] else None
def compact(r):
 return dict(name=r['name'],heap_mib=val(r,'usedSize'),heap_committed_mib=val(r,'totalSize'),
             backing_mib=val(r,'backingStorageSize'),embedder_mib=val(r,'embedderHeapUsedSize'),
             renderer_rss_mib=rss(r,'renderer'),gpu_rss_mib=rss(r,'GPU'),**r['dom'],
             **{k:r[k] for k in ('drags','peak_units','seconds','wave_transitions') if k in r})
menus=[r for r in rows if r['collect_garbage']]
ends=[r for r in rows if r['name'].endswith('-end')]
assert len(menus)==7 and len(ends)==6 and all(not r['playing'] for r in menus) and all(r['playing'] and r['drags'] and r['peak_units'] for r in ends)
image=Image.new('RGB',(762,215),'#172432')
draw=ImageDraw.Draw(image);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(name,note) in enumerate([('match','İlk maçta'),('returned','Altıncı maçtan sonra ana menü')]):
 im=Image.open(p/f'{name}.png');im.thumbnail((377,189));image.paste(im,(i*381,22))
 draw.text((i*381+4,3),note,font=font,fill='white')
image.save('B07-ALTI-MAC.webp',quality=78)
warm=[compact(r) for r in menus[2:]]
last_first={k:round(warm[-1][k]-warm[0][k],2) for k in ('heap_mib','backing_mib','renderer_rss_mib','nodes','jsEventListeners') if None not in (warm[-1].get(k),warm[0].get(k))}
print(json.dumps({'warm_last_minus_first':last_first,'sha256':d['sha256'],'width':d['width'],'no_page_errors':True,'rows':[compact(r) for r in rows]},indent=2))
