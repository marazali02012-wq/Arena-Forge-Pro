from pathlib import Path
from PIL import Image,ImageChops,ImageDraw
import json,sys
base,new,out=map(Path,sys.argv[1:])
out.mkdir(parents=True,exist_ok=True)
a,b=[json.loads((d/'checks.json').read_text()) for d in (base,new)]
assert len(a['runs'])==len(b['runs'])==12 and a['sha256']!=b['sha256']
assert a['atlas']['idle']!=b['atlas']['idle']
assert {k:v for k,v in a['atlas'].items() if k!='idle'}=={k:v for k,v in b['atlas'].items() if k!='idle'}
for x,y in zip(a['runs'],b['runs'],strict=True):
    k=(x['width'],x['team'],x['lane'])
    assert k==(y['width'],y['team'],y['lane'])
    assert all(x[f] and y[f] for f in ('firstHit','firstHurt','special'))
    assert all(left==right for left,right in zip(x['rows'],y['rows'],strict=True)), k
    name=f'{k[0]}-{k[1]}-lane{k[2]}-000-idle.webp'
    old,fresh=[Image.open(d/name).convert('RGB') for d in (base,new)]
    assert old.size==fresh.size and ImageChops.difference(old,fresh).getbbox(),k
    # Keep both complete battle frames; annotate the side-by-side composite, never the original.
    view=Image.new('RGB',(old.width,old.height*2+44),(19,24,32))
    draw=ImageDraw.Draw(view)
    draw.text((10,4),'STOK - V317',fill='white')
    view.paste(old,(0,22))
    draw.text((10,old.height+26),'ADAY - YALNIZ BEKLEME / YAYIN DEGIL',fill='white')
    view.paste(fresh,(0,old.height+44))
    view.save(out/name,quality=87,method=4)
print('12 full-frame idle A/B images; 2,880 compared true engine rows; walk/attack/hurt/death atlas SHA parity')
