"""Compare the three fixed-camera render passes. Only changed rig rows score parity."""
import json,sys
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
from collections import Counter

def read(folder):
    folder=Path(folder)
    rows=json.loads((folder/'units.json').read_text())
    assert len(rows)==len(set(x[0] for x in rows))==59
    groups=[Image.open(p).convert("RGB") for p in sorted(folder.glob("group*.png"))]
    assert len(groups)==20
    return {row[0]:(row[1],groups[i//3].crop((i%3*192,0,i%3*192+192,200))) for i,row in enumerate(rows)}

before,gl,after=map(read,sys.argv[1:4])
assert before.keys()==after.keys()==gl.keys()
sheet=Image.new('RGB',(8*136,8*157),'#161b26')
g=ImageDraw.Draw(sheet)
bad=[]
metrics=[]
for i,(name,(kind,img)) in enumerate(after.items()):
    x,y=(i%8)*136,(i//8)*157
    sheet.paste(img.resize((132,137),Image.Resampling.LANCZOS),(x,y))
    g.text((x,y+138),str(i+1)+' '+name.split('_',1)[-1][:16],fill='white')
    if kind is None or np.asarray(img).std()<5:
        bad.append(name)
    if kind=='rig' and before[name][0]==gl[name][0]==kind:
        def crop(im):
            return np.asarray(im,dtype=float)[38:169,38:154]
        ref=crop(gl[name][1])
        metrics.append([np.abs(crop(im)-ref).mean() for im in (before[name][1],img)])
sheet.save(sys.argv[4],quality=91)
print(Counter(v[0] for v in after.values()),'suspect',bad)
print('rig crops, RGB MAE vs shader',len(metrics),np.mean(metrics,axis=0))
