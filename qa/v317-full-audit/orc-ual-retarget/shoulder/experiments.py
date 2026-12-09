from pathlib import Path
exec(open(str(Path(__file__).with_name("stress.py"))).read().split("base=dump")[0])
mod=next(x for x in o.modifiers if x.type=='ARMATURE'); orig=mod.use_deform_preserve_volume
base=dump('original',clips); values=[base]
mod.use_deform_preserve_volume=not orig
values.append(dump('volume_flip',clips))
mod.use_deform_preserve_volume=orig
a,b=edges.T; A=np.r_[a,b];B=np.r_[b,a]
dist=np.linalg.norm(rest[A]-rest[B],axis=1)
# Include exactly coincident UV seam vertices without touching disconnected props.
_,inv=np.unique(np.round(rest,6),axis=0,return_inverse=True)
seams=np.bincount(inv)
def smooth(k,blend):
 P=W.copy(); n=len(seams)
 for _ in range(k):
  s=np.zeros_like(P); np.add.at(s,A,P[B]);cnt=np.bincount(A,minlength=len(P))[:,None]
  ave=(s+P)/(1+cnt)
  weld=np.zeros((n,P.shape[1]));np.add.at(weld,inv,ave)
  ave=weld[inv]/seams[inv,None]
  P[sel]=P[sel]*(1-blend)+ave[sel]*blend
 P[P<.001]=0;P/=np.maximum(1e-9,P.sum(axis=1,keepdims=True))
 return P
groups=o.vertex_groups
def apply(P):
 for j,g in enumerate(groups):
  old=sel[W[sel,j]>0]
  if len(old):g.remove(old.tolist())
  inds=sel[P[sel,j]>0]
  for i in inds:
   g.add([int(i)],float(P[i,j]),'REPLACE')
def clean_apply(P):
 for g in groups:g.remove(sel.tolist())
 apply(P)
cases=[]
for k,blend in ((4,.48),(10,.60),(18,.68)):
 P=smooth(k,blend);clean_apply(P)
 x=dump(f'smooth_{k}',clips);values.append(x);cases.append((x,P)); print(x,flush=True)
# Prefer usable strike with the smallest equally safe edit.
good=[(x,P) for x,P in cases if x['clips']['Ork_Strike']['p99']<=2.75 and x['clips']['Ork_Strike']['double']<.80*base['clips']['Ork_Strike']['double'] and all(x['clips'][k]['p99']<=base['clips'][k]['p99']*1.05 for k in clips if k!='Ork_Strike')]
if good:
 pick,P=good[0]; clean_apply(P)
 r.animation_data.action=bpy.data.actions['Ork_Idle'];s.frame_set(1)
 bpy.ops.wm.save_as_mainfile(filepath=str(Path(out).with_name('candidate.blend')))
else:pick=None
Path(out).write_text(json.dumps(dict(original_preserve_volume=orig,values=values,selected=pick),indent=2)+'\n')
