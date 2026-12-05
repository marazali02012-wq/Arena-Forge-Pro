#!/usr/bin/env python3
"""M07: stock 2D emergence and directional area-hit recoil; QA-only."""
from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='a04fe532365f6d495686d234b8becb4190d511178e1c58508429674a200fffb0'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  dive:{life:.32,kick:.081,lean:.198,down:.087,p:4},","""  dive:{life:.32,kick:.081,lean:.198,down:.087,p:4},
  quake:{life:.38,kick:.146,lean:.267,down:.123,p:5},""")
edit("  else if(special&&id==='afn_bulut_dalgici')name='dive';","""  else if(special&&id==='afn_bulut_dalgici')name='dive';
  else if(special&&id==='afn_toprak_yarici')name='quake';""")
edit("   ctx.translate(x, y0);\n   if(recoil){","""   if(ramPose?.earthDepth>0){
     // Screen-space ground plane. Never paint a submerged part of the body.
     const bed=y+2;
     ctx.beginPath();ctx.rect(x-px*2,bed-px*3,px*4,px*3);ctx.clip();
   }
   ctx.translate(x,y0+(ramPose?.earthDepth||0)*px);
   if(recoil){""")
edit("AF285_DEFS.afn_toprak_yarici={","""const afM07Emergence=new WeakMap();
AF285_DEFS.afn_toprak_yarici={""")
edit("""    af285AreaHit(u,u.x,.094,.97,true,3,5);
    af285LibEmit(u,'fx_302_earth',u.x,u.lane,.80,0,15,1.44);
  },
};""","""    afM07Emergence.set(u,c);
    af285AreaHit(u,u.x,.094,.97,true,3,5);
    af285LibEmit(u,'fx_302_earth',u.x,u.lane,.80,0,15,1.44);
  },
  pose(s,p,u){
    if(u._afBattleGhost)return null;
    if(s===AF285_WIND){
      const t=Math.max(0,(p-.16)/.84),depth=.74*t*t;
      return {state:'walk',frame:p<.45?2:1,ramPose:{earthDepth:depth}};
    }
    // CAST remains wholly inside the original buried renderer; no enemy reveal.
    if(s!==AF285_REC||afM07Emergence.get(u)!==u._af285C)return null;
    const t=Math.min(1,p/.60),depth=.57*(1-t)*(1-t);
    const frame=p<.18?1:p<.38?2:p<.58?3:p<.77?5:7;
    return {state:'attack',frame,ramPose:{earthDepth:depth}};
  },
};""")
back=s
for b,a in reversed(undo):
 assert back.count(b)==1
 back=back.replace(b,a,1)
assert back.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
