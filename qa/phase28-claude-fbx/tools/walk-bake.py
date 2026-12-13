"""Bake synthesized 8-frame walk atlases (4x2, 0.75 scale) as WebP data URIs + params."""
import json,base64,io,sys
import numpy as np
from PIL import Image
sys.path.insert(0,'.')
from synth import cell,synth
SRC='/var/tmp/afp-326/warp/'
SPEC={'a06':('afA06Sprite.png',352,0,176,310,{}),'a07':('afA07Sprite.png',352,0,176,310,{'step':.13,'lift':.075}),'a15':('afA15Sprite.png',384,0,190,340,{'step':.13,'lift':.075})}
K=.75;out={}
for key,(f,cs,idx,ax,ay,kw) in SPEC.items():
    img=Image.open(SRC+f).convert('RGBA');a=cell(img,idx,cs)
    fr,info=synth(a,**kw)
    c2=round(cs*K);sheet=Image.new('RGBA',(c2*4,c2*2),(0,0,0,0))
    for i,r in enumerate(fr):
        im=Image.fromarray(np.clip(r,0,255).astype(np.uint8),'RGBA').resize((c2,c2),Image.LANCZOS)
        sheet.alpha_composite(im,((i%4)*c2,(i//4)*c2))
    b=io.BytesIO();sheet.save(b,'WEBP',quality=90,method=6,alpha_quality=100);uri='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    sheet.save(f'bake-{key}.png')
    out[key]={'cs':cs,'c2':c2,'ax':ax,'ay':ay,'A':round(float(info['A']),2),'uri':uri}
    print(key,c2,len(uri),info['A'])
json.dump(out,open('bake2.json','w'))
