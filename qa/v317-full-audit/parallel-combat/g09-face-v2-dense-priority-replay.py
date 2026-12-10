#!/usr/bin/env python3
"""QA heuristic on captured glyph/body geometry only; not browser/runtime/feasibility proof."""
import argparse,collections,json,math
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('trace',type=Path);opt=p.parse_args()
source=json.loads(opt.trace.read_text())
for name, frames in source['rows'].items():
 W=int(name[:3]);prev={};fail=[];heads0=heads1=0;events=0;raw_jump=0
 for i,f in enumerate(frames):
  heads=[(u['head'][0],u['head'][1],max(4,min(8,u['vis'][2]*.11))) for u in f['actors'] if u['hp']>0 and u['head'] and u['vis']]
  source_slots=sorted(f['paint'],key=lambda d:d['layout']['id'])
  active={};used=[]
  for d in source_slots:
   gid=d['layout']['id'];x=d['x'];l,t,r,b=d['rect'];fmt=d['t'].startswith('-') and d['t'][1:].replace('.','',1).isdigit()
   if not fmt:used.append((l,t,r,b));active[gid]=(x,x);continue
   def free(nx):
    shift=nx-x; a=l+shift;c=r+shift
    return a>=2 and c<=W-2 and all(c+3<=L or a-3>=R or b+3<=T or t-3>=B for L,T,R,B in used)
   def obstruct(nx):
    shift=nx-x
    return sum(r+shift>=qx-rr and l+shift<=qx+rr and b>=qy-rr and t<=qy+rr for qx,qy,rr in heads)
   sign=-1 if x>W/2 else 1;old=prev.get(gid)
   def preference(nx):
    return (obstruct(nx),abs(nx-x), 0 if sign*(nx-x)>=0 else 1)
   if old:
    ox,old_raw=old
    # Respect already visible glyph within 3.2px added to any original baseline movement.
    lo=max(x-28,ox-3.2-abs(x-old_raw));hi=min(x+28,ox+3.2+abs(x-old_raw))
    nx=next((v for v in sorted({ox,x,lo,hi,*range(math.ceil(lo),math.floor(hi)+1)},key=lambda nx:(abs(nx-ox),abs(nx-x))) if lo<=v<=hi and free(v)),None)
   else:
    nx=next((v for v in sorted([x+dd for dd in range(-28,29,2)],key=preference) if free(v)),None)
   if nx is None:
    fail.append((i,gid,d['t'],round(x,2),old))
    nx=x
   if old:raw_jump=max(raw_jump,max(0.,abs(nx-old[0])-abs(x-old[1])))
   if d['alpha']>=.5:
    heads0+=obstruct(x);heads1+=obstruct(nx)
   active[gid]=(nx,x);used.append((l+nx-x,t,r+nx-x,b));events+=1
  prev=active
 print(json.dumps(dict(source=source['sha'],case=name,steps=len(frames),events=events,heuristicHeadRectBefore=heads0,heuristicHeadRectAfter=heads1,noHeldLegalSlot=len(fail),firstNoSlot=fail[:8],maxExtraStep=raw_jump,note="Captured glyph bounds + padding only; no HUD/caption data, no true re-render, no claim of global infeasibility."),ensure_ascii=False))
