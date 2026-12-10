"""Non-writing projected source-mask check. Does not simulate browser or prove anatomical acceptance."""
import sys,re,hashlib,zipfile,json
from base64 import b64decode
from pathlib import Path
from io import BytesIO
from PIL import Image
import numpy as np
before,after=map(lambda p:Path(p).read_bytes(),sys.argv[1:3])
def field(source,k):
    found=re.findall(rb'"afn_gece_yirticisi/'+k.encode()+rb'":"data:image/webp;base64,([A-Za-z0-9+/=]+)"',source)
    assert len(found)==1,k
    return b64decode(found[0])
keys=['idle','walk','attack','skill','hurt','death']
data={k:field(before,k) for k in keys}
assert all(field(after,k)==data[k] for k in keys)
def atlas(payload, cols, rows):
    im=Image.open(BytesIO(payload)).convert('RGBA')
    assert im.size==(240*cols,240*rows)
    return [im.crop((x,y,x+240,y+240)) for y in range(0,im.height,240) for x in range(0,im.width,240)]
def mask(im):return np.array(im)[:,:,3]>=128
def tops(m):
    return [int(np.nonzero(m[:,l:r])[0].min()) for l,r in [(20,76),(80,150),(130,234)]]
ws=[mask(i) for i in atlas(data['walk'],8,4)]
def transform(cell,bridge,cut=144):
    new=cell.copy()
    strip=cell.crop((0,0,240,cut)).resize((240,round(cut*(1-bridge))), Image.Resampling.BILINEAR)
    new.paste((0,0,0,0),(0,0,240,cut));new.paste(strip,(0,cut-strip.height));return new
def iou(m):
    return float(np.mean([(w[:134,:]&m[:134,:]).sum()/(w[:134,:]|m[:134,:]).sum() for w in ws]))
r={'base_sha':hashlib.sha256(before).hexdigest(),'candidate_sha':hashlib.sha256(after).hexdigest(),
   'all_atlas_bytes_equal':{k:hashlib.sha256(v).hexdigest() for k,v in data.items()},'walk_region_tops':sorted({tuple(tops(w)) for w in ws}), 'states':{}}
for k in ['attack','skill']:
    cell=atlas(data[k],4,2)[0]; vals=[]
    for ms in [0,16,32,48,64,80,96]:
        amount=.14*(1-ms/.096e3)
        changed=transform(cell,amount)
        assert changed.crop((0,144,240,240)).tobytes()==cell.crop((0,144,240,240)).tobytes()
        ma=mask(changed)
        vals.append({'ms':ms,'shift':round(amount,5),'upper_IoU':round(iou(ma),5),'front_middle_back_raw_tops':tops(ma)})
    r['states'][k]=vals
print(json.dumps(r,indent=2))
