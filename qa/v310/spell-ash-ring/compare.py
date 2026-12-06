from pathlib import Path
import json,hashlib
from PIL import Image
read=lambda p:json.loads(Path(p).read_text())
rows=[];samples=ticks=onset=other_strokes=max_stamps=0
for low in (0,1):
 b=read(f'old-{low}/result.json');n=read(f'new-{low}/result.json')
 assert b['low']==n['low']==bool(low) and len(b['rows'])==len(n['rows'])==23
 for left,right in zip(b['rows'],n['rows'],strict=True):
  key=left['key'];assert key==right['key']
  width=right['pre']['W'];T=right['tr'];assert len(T)==len(left['tr'])==256
  for j,(a,c) in enumerate(zip(left['tr'],T,strict=True)):
   ticks+=1
   for k in ('now','zs','render','hp','state','portal','cd','events','casts','errors','onset'):assert a[k]==c[k],(key,k,j,a[k],c[k])
   assert abs(c['now']-(10+.04*(j+1)))<1e-7
   if not c['render']:continue
   samples+=1;onset+=c['onset'];other_strokes+=c['dashes'];max_stamps=max(max_stamps,c['stamps'])
   zs=[z for z in c['zs'] if z[2]==.12]
   assert len(zs)==len(c['geom'])==c['stamps']
   assert c['dashes']+c['stamps']==a['dashes']
   for z,g in zip(zs,c['geom'],strict=True):
    f,x,y,w,h,alpha=g
    center=width*(.08+.84*z[1]);rr=z[2]*width*.84;age=c['now']-z[3]
    assert abs(x+w/2-center)<1e-7 and abs(w-rr*2.18)<1e-7 and abs(h-w*103/210)<1e-7 and .88<=alpha<=1
    assert f==210*(2*(int(age*7)%4) if low else int(age*14)%8)
  if 'dual' in key:assert any(t['stamps']==2 for t in T)
  if 'mixed' in key:assert any(t['stamps']==1 and t['dashes']==1 for t in T)
  if 'regression' in key:assert all(t['stamps']==0 for t in T) and any(t['dashes'] for t in T)
  if any(m in key for m in ('plain','dual','edge')):assert sum(t['onset'] for t in T)>0
  first=next(j for j,v in enumerate(T) if v['zs'])
  end=max(j for j,v in enumerate(T) if v['zs'])+1
  assert not T[end]['zs']
  rows.append(dict(case=key,low=bool(low),activation=first,expiration=end,hp=T[-1]['hp'],onset_blits=sum(t['onset'] for t in T)))
im=Image.open('wall.webp').convert('RGBA')
assert im.size==(1680,103)
edges=[]
for j in range(8):
 p=im.getchannel('A').crop((210*j,0,210*(j+1),103))
 l,t,r,b=p.point(lambda a:255 if a>=120 else 0).getbbox()
 assert l>=7 and r<=205 and t>0 and b<103
 edges.append([round((x-105)/210*2.18,4) for x in (l,r-1)])
assert len(rows)==46 and ticks==11776 and max_stamps==2
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
print(json.dumps(dict(paired_scenarios=len(rows),paired_40ms_motor_ticks=ticks,paired_canvas_samples=samples,preserved_onset_draws=onset,
 different_spell_zone_unchanged_strokes=other_strokes,peak_wall_draws=max_stamps,opaque_edge_relative_to_radius=edges,atlas_bytes=Path('wall.webp').stat().st_size,
 atlas_sha256=sha('wall.webp'),candidate_sha256=sha('new.html'),cases=rows),ensure_ascii=False,indent=2))
