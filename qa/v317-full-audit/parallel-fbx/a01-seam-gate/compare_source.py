"""Read-only A01 authored raster gate, no source image written."""
import re,json,sys,hashlib
from pathlib import Path
from io import BytesIO
from base64 import b64decode
from PIL import Image, ImageCms
import numpy as np
runtime, trace=map(Path,sys.argv[1:3])
html=runtime.read_bytes(); H=lambda x:hashlib.sha256(x).hexdigest()
keys='idle walk attack skill hurt death'.split()
assets={}
for k in keys:
 hit=re.findall(rb'"afn_gece_yirticisi/'+k.encode()+rb'":"data:image/webp;base64,([A-Za-z0-9+/=]+)"',html)
 assert len(hit)==1,k
 assets[k]=b64decode(hit[0])
expected=json.loads(Path(sys.argv[3]).read_text())['all_atlas_bytes_equal']
assert {k:H(v) for k,v in assets.items()}==expected
atl={k:Image.open(BytesIO(v)).convert('RGBA') for k,v in assets.items()}
def cell(k,i):
 a=atl[k]; n=a.width//240; s,t=i%n*240,i//n*240
 return a.crop((s,t,s+240,t+240))
def squash(a,by):
 out=a.copy(); pivot=144
 top=a.crop((0,0,240,pivot)).resize((240,round(pivot*(1-by))),Image.Resampling.BILINEAR)
 out.paste((0,0,0,0),(0,0,240,pivot));out.paste(top,(0,pivot-top.height))
 assert a.crop((0,pivot,240,240)).tobytes()==out.crop((0,pivot,240,240)).tobytes()
 return out
def parts(im):
 arr=np.array(im); mask=arr[:,:,3]>=128
 purple=(mask&(arr[:,:,0].astype(int)-arr[:,:,1]>=12)&(arr[:,:,2].astype(int)-arr[:,:,1]>=10))
 lab=np.array(ImageCms.profileToProfile(im.convert('RGB'),ImageCms.createProfile('sRGB'),ImageCms.createProfile('LAB'),outputMode='LAB'),dtype=np.float64)
 lab[:,:,0]*=100/255
 return mask,purple,lab
def stats(a,b):
 ri={}; regions={'front':(20,76),'torso':(80,150),'rear':(130,234)}
 for k,(l,r) in regions.items():
  se=np.s_[:144,l:r]
  qa,pa,la=[x[se] for x in a];qb,pb,lb=[x[se] for x in b]
  ya,xa=np.nonzero(qa);yb,xb=np.nonzero(qb)
  paL=la[pa,0];pbL=lb[pb,0]
  mask=qa&qb; pe=np.linalg.norm((la-lb)[mask],axis=-1)
  ri[k]={'tops':[int(ya.min()),int(yb.min())],'alpha_area':[int(qa.sum()),int(qb.sum())],
        'alpha_centre_y':[round(float(ya.mean()),2),round(float(yb.mean()),2)],
        'silhouette_iou':round(float(mask.sum()/(qa|qb).sum()),4),
        'purple_fraction':[round(float(pa.sum()/qa.sum()),4),round(float(pb.sum()/qb.sum()),4)],
        'purple_median_Lstar':[round(float(np.median(paL)),2),round(float(np.median(pbL)),2)],
        'shared_mask_mean_Lab76_spatial':round(float(pe.mean()),2)}
 return ri
ws=[parts(cell('walk',i)) for i in range(32)]
adj=[stats(ws[i],ws[(i+1)%32]) for i in range(32)]
t=json.loads(trace.read_bytes())
assert t['sha']=='ece79020c467a7c14faac5a2960be84acb901b1663ea4c25078955b2ffd1f87d'
first={}
for r in t['runs']:
 i=next(i for i,x in enumerate(r['steps']) if x['frames'][0]['bridge']>0)
 old=r['steps'][i-1]['frames'][0]; new=r['steps'][i]['frames'][0]
 assert old['state']=='walk' and new['frame']==0 and new['bridge']==.14
 first.setdefault(new['state'],(old['paw'],i,new['scale']))
results={}
for state,(phase,tick,scale) in first.items():
 a=ws[phase]; b=cell(state,0); baseline=stats(a,parts(b));bridge=stats(a,parts(squash(b,.14)))
 search=[]
 for key in ('idle','attack','skill'):
  for frame in range(8):
   for amount in (0,.14):
    cur=stats(a,parts(squash(cell(key,frame),amount)))
    res={r:cur[r]['tops'][1]-cur[r]['tops'][0] for r in ('front','torso','rear')}
    score=round(float(np.mean([cur[r]['silhouette_iou'] for r in res])),4)
    search.append({'key':key,'frame':frame,'compression':amount,'valid_existing_entry':key==state and frame==0,
           'band_top_native_residuals':res,'max_abs_top_residual':max(map(abs,res.values())),'mean_silhouette_iou':score,
           'rear_purple_Lstar':cur['rear']['purple_median_Lstar'],'rear_purple_fraction':cur['rear']['purple_fraction']})
 assert all(x['max_abs_top_residual']>2 for x in search)
 results[state]={'source_walk_cell':phase,'first_tick':tick,'css_per_native_px':scale/3,'stock':baseline,'bridge':bridge,
       'rear_top_css_residual':round(abs(bridge['rear']['tops'][1]-bridge['rear']['tops'][0])*scale/3,4),
       'best_existing_by_top':sorted(search,key=lambda x:(x['max_abs_top_residual'],-x['mean_silhouette_iou']))[:4],
       'existing_cells_tested':len(search)}
print(json.dumps({'runtime_sha':H(html),'trace_sha':t['sha'],'native_scope':'upper 0..143 px only; band geometry heuristic, not bone tracking',
  'adjacent_walk_controls':{r:{'max_top_px':max(abs(x[r]['tops'][1]-x[r]['tops'][0]) for x in adj),
                              'max_purple_Lstar_delta':max(abs(x[r]['purple_median_Lstar'][1]-x[r]['purple_median_Lstar'][0]) for x in adj),
                              'max_purple_coverage_delta':max(abs(x[r]['purple_fraction'][1]-x[r]['purple_fraction'][0]) for x in adj)}
                            for r in ('front','torso','rear')},'transitions':results},indent=2))
