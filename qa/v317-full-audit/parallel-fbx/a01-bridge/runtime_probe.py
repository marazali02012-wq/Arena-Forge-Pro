"""Check two real engine capture traces and paired rendered lower-region screen differences (lossy WebP)."""
import json,sys
from pathlib import Path
import numpy as np
from PIL import Image
from zipfile import ZipFile
from io import BytesIO
stock,trial,walk_path,zippath=map(Path,sys.argv[1:5])
a,b=[json.loads((p/'trace.json').read_bytes()) for p in (stock,trial)]
assert a['sha']=='fdba4d5f0c1fe1bcce6b73977f3d9c0df3a53b1dade51bbe05825df57c713fa6'
assert b['sha']=='ece79020c467a7c14faac5a2960be84acb901b1663ea4c25078955b2ffd1f87d'
assert [r['key'] for r in a['runs']]==[r['key'] for r in b['runs']]
def rgba(data):return Image.open(BytesIO(data)).convert('RGBA')
walk=rgba(walk_path.read_bytes())
arc=ZipFile(zippath)
def get(state,i):
    ats=walk if state=='walk' else rgba(arc.read(state+'.webp'))
    col,row=i%(ats.width//240),i//(ats.width//240)
    return ats.crop((col*240,row*240,(col+1)*240,(row+1)*240))
def mask(cell):return np.array(cell)[:,:,3]>=128
def bridge_top(frm):
    pose=get(frm['state'],frm['frame'])
    shift=frm['bridge']
    if shift:
        dst=round(144*(1-shift))
        upper=pose.crop((0,0,240,144)).resize((240,dst),Image.Resampling.BILINEAR)
        pose.paste((0,0,0,0),(0,0,240,144));pose.paste(upper,(0,144-dst))
    m=mask(pose)
    return [int(np.nonzero(m[:,l:r])[0].min()) for l,r in ((20,76),(80,150),(130,234))]
outputs=[]
total=0
for x,y in zip(a['runs'],b['runs'],strict=True):
 key=x['key']; steps=list(zip(x['steps'],y['steps'],strict=True)); active=[]
 total+=len(steps)
 for tick,(old,new) in enumerate(steps):
    assert {k:v for k,v in old.items() if k!='frames'}=={k:v for k,v in new.items() if k!='frames'},(key,tick)
    assert len(old['frames'])==len(new['frames'])
    for i,(of,nf) in enumerate(zip(old['frames'],new['frames'],strict=True)):
     assert {k:v for k,v in of.items() if k!='bridge'}=={k:v for k,v in nf.items() if k!='bridge'},(key,tick)
     if nf['bridge']:
      assert 0<nf['bridge']<=.14 and nf['feet']==61 and nf['state'] in ('attack','skill') and nf['nativeW']==960
      active.append((tick,i,of,nf))
 if not active:
    outputs.append({'case':key,'bridged':False})
    continue
 t0,slot,of,nf=active[0]
 pf=steps[t0-1][1]['frames'][slot]
 assert pf['state']=='walk' and pf['nativeW']==1920 and abs(nf['bridge']-.14)<1e-8
 pa=mask(get('walk',pf['paw']))
 pt=[int(np.nonzero(pa[:,l:r])[0].min()) for l,r in ((20,76),(80,150),(130,234))]
 old=bridge_top(of);new=bridge_top(nf)
 fname=f'{key}-t{t0:03}.webp'; raster=None
 if (stock/fname).is_file() and (trial/fname).is_file():
    capt=[Image.open(q/fname).convert('RGB') for q in (stock,trial)]
    assert capt[0].size==capt[1].size
    width=y['width']; sw,sh=capt[0].size
    scale=nf['scale']; size=80*scale;grounded=nf['y']-nf['feet']*scale
    cx=nf['x']; xp=tuple(round(v*sw/width) for v in (cx-size*.42,cx+size*.42))
    yp=tuple(round(v*sh/360) for v in (grounded+(144/240)*size+4,grounded+(182/240)*size+1))
    assert xp[0]<xp[1] and yp[0]<yp[1],(key,capt[0].size)
    diff=np.abs(np.array(capt[0].crop((xp[0],yp[0],xp[1],yp[1])),dtype=np.int16)-np.array(capt[1].crop((xp[0],yp[0],xp[1],yp[1])),dtype=np.int16))
    raster={'lower_strip_rgb_mae':round(float(diff.mean()),4),'lower_strip_rgb_p95':round(float(np.percentile(diff,95)),4),'lower_strip_pixels':int(diff.size/3)}
 outputs.append({'case':key,'bridged':True,'t':t0,'duration_samples':len(active),'pre_walk_tops':pt,'stock_attack_tops':old,'new_attack_tops':new,'source_pivot':144,'screen_lower_strip':raster})
print(json.dumps({'stock':a['sha'],'candidate':b['sha'],'exact_trace_ticks':total,'case_results':outputs},indent=2))
