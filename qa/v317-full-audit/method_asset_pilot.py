#!/usr/bin/env python3
"""Exact Phase 28 A01 asset-only pilot; no visual or runtime acceptance."""
import base64, hashlib, io, json, sys, time
from pathlib import Path
from PIL import Image
import numpy as np
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
s=raw.decode(); k='const embedded='; assets=json.JSONDecoder().raw_decode(s[s.index(k)+len(k):])[0]
prefix='afn_gece_yirticisi/'; results=[]
for key, uri in assets.items():
    if not key.startswith(prefix):continue
    source=base64.b64decode(uri.split(',')[1]); im=Image.open(io.BytesIO(source)).convert('RGBA'); variants=[]
    for fmt,opts in [('WEBP',{'lossless':True,'method':6,'exact':True}),('PNG',{'optimize':True})]:
        dest=io.BytesIO();t=time.monotonic();im.save(dest,format=fmt,**opts);data=dest.getvalue();encode=time.monotonic()-t
        t=time.monotonic();dec=Image.open(io.BytesIO(data)).convert('RGBA');dec.load();decode=time.monotonic()-t
        a=np.asarray(im);b=np.asarray(dec);same=bool(np.array_equal(a,b));visible=bool(np.array_equal(a[a[:,:,3]>0],b[a[:,:,3]>0]) and np.array_equal(a[:,:,3],b[:,:,3]))
        variants.append({'format':fmt,'bytes':len(data),'rgba_exact':same,'visible_rgba_exact':visible,'encode_seconds':round(encode,4),'decode_seconds':round(decode,4)})
    results.append({'state':key.split('/')[1],'original_bytes':len(source),'size':im.size,'variants':variants})
assert len(results)==6
orig=sum(r['original_bytes'] for r in results); best=sum(min([r['original_bytes']]+[v['bytes'] for v in r['variants'] if v['rgba_exact']]) for r in results)
print(json.dumps({'method':'TEXTURE-COMPRESS','assets':6,'original_bytes':orig,'exact_best_bytes':best,'saved_bytes':orig-best,'details':results,'scope':'decoded RGBA comparison only; no Android memory, load or rendering measurement'}))
# MOTION-SELECT: offline silhouette comparison, same normalized 80px cell and ground anchor.
# Compare 32 real walk images to 8 attack preparation/impact/recovery frames;
# do not change attack frame order, event timings or infer physical limb correspondences.
def image(state):return Image.open(io.BytesIO(base64.b64decode(assets[prefix+state].split(',')[1]))).convert('RGBA')
walk=image('walk'); attack=image('attack');assert walk.size==(1920,960) and attack.size==(960,480)
def masks(im,cols,rows,cell):
    out=[]
    for i in range(cols*rows):
        a=im.crop((i%cols*cell,i//cols*cell,(i%cols+1)*cell,(i//cols+1)*cell)).getchannel('A')
        out.append(np.asarray(a.resize((80,80),Image.Resampling.BOX))>32)
    return out
w=masks(walk,8,4,240);a=masks(attack,4,2,240)
def dist(x,y):return int(np.count_nonzero(x^y))
base=[dist(x,a[0]) for x in w];best=[min(dist(x,y) for y in a) for x in w];selected=[int(np.argmin([dist(x,y) for y in a])) for x in w];assert all(x<=y for x,y in zip(best,base))
print(json.dumps({'method':'MOTION-SELECT','comparisons':len(w)*len(a),'walk_frames':len(w),'attack_frames':len(a),'mean_first_frame_difference':sum(base)/len(base),'mean_nearest_difference':sum(best)/len(best),'noninitial_selected':sum(x!=0 for x in selected),'selection':selected,'scope':'offline alpha silhouettes; selecting arbitrary attack frame can skip anticipation/impact; rejected runtime change'}))

exact_saved=sum(r['original_bytes']-min([r['original_bytes']]+[v['bytes'] for v in r['variants'] if v['rgba_exact']]) for r in results)
assert exact_saved>0 and len(selected)==32
print(json.dumps({'assetCount':len(results),'exactSavingPositive':exact_saved>0,'motionComparisons':len(w)*len(a),'noninitialSelected':sum(x!=0 for x in selected)}))
