from pathlib import Path
import json,math,sys
a,b=[json.loads(Path(n).read_text()) for n in sys.argv[1:3]]
assert len(a)==len(b)
cases=[];n=0;ghost=0
for x,y in zip(a,b):
 label=y['label'];k=label.rsplit('-',1)[-1]
 assert x['label']==label and x['init']==y['init'] and len(x['trace'])==len(y['trace']),label
 for p,q in zip(x['trace'],y['trace']):
  assert {i:j for i,j in p.items() if i not in ('poses','draws','sheets','fx')}=={i:j for i,j in q.items() if i not in ('poses','draws','sheets','fx')},(label,q['t'])
  assert [f[1:] for f in p['fx']]==[f[1:] for f in q['fx']],(label,q['t'],'native effect timing/position')
  n+=1
 f,h=y['trace'][-1]['fx'],y['trace'][-1]['hits']
 effects={fx[0]:fx for p in y['trace'] for fx in p['fx']}
 before_sheet={tuple(v) for p in x['trace'] for v in p['sheets']}
 after_sheet={tuple(v) for p in y['trace'] for v in p['sheets']}
 draws=[d for p in y['trace'] for d in p['draws']];poses=[p for z in y['trace'] for p in z['poses']]
 if k in ('normal','move','cap','absent','stun'):
  assert not effects and not after_sheet and not draws and not h,label
  if k=='normal':assert y['trace'][-1]['norm'] and not poses,label
  if before_sheet:ghost+=1
 else:
  assert len(effects)==1 and before_sheet==after_sheet and len(after_sheet)==1,label
  _,cen,t0,span=next(iter(effects.values()))
  assert span==3 and next(iter(after_sheet))==(cen,t0,3),label
  assert all((p['t']<t0+3 or not p['pool']) for p in y['trace']),label
  assert all(math.isclose(u[1],y['init'][0]*.19) for u in h),label
  ticks=sorted({u[6] for u in h});targets={u[0] for u in h}
  assert all(u[0]!=7 for u in h),label
  if k in ('full','lite'):
   assert len(h)==30 and len(ticks)==6 and len(targets)==5 and 3 not in targets,label
   assert all(sum(hh[6]==t for hh in h)==5 for t in ticks),label
   assert all(math.isclose(t, t0+.2+.5*j,abs_tol=.041) for j,t in enumerate(ticks)),label
   assert all(u[2]-u[3]==8 for u in h),label
  if k=='exit':assert len(h)==5 and len(ticks)==1,label
  if k=='enter':
   assert any(z[0]==3 and z[6]>ticks[0] for z in h) and not any(z[0]==3 and z[6]==ticks[0] for z in h),label
  if k=='ward': assert any(u[0]==2 and u[2]==u[3] and u[5]<u[4] for u in h),label
  if k=='immune': assert any(u[0]==2 and u[2]==u[3] for u in h),label
  if k=='lite':assert not draws and not poses,label
  else:
   assert len(draws)>=55 and all(d[:2]==[cen,t0] and d[2]>15 for d in draws),(label,draws[:2])
   assert len({round(r[1]) for r in poses if r[0]=='summon'})>=10,label
 cases.append(dict(case=label,steps=len(y['trace']),recorded_hits=len(h),ground_frames=len(draws),old_ghost=bool(before_sheet and not after_sheet)))
print(json.dumps(dict(cases=len(cases),ticks=n,old_ghost=ghost,details=cases),indent=2))

