#!/usr/bin/env python3
"""M08: use original Gölge Suikastçı atlas; strike tiles only on the real dash."""
from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='7bc6da8e8075ada338aee69b8c330c4f98f922331490727988b30e5a77350e48'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  quake:{life:.38,kick:.146,lean:.267,down:.123,p:5},","""  quake:{life:.38,kick:.146,lean:.267,down:.123,p:5},
  shadowCut:{life:.25,kick:.119,lean:.285,down:.029,p:4},""")
edit("  else if(special&&id==='afn_toprak_yarici')name='quake';","""  else if(special&&id==='afn_toprak_yarici')name='quake';
  else if(special&&id==='af37_golge_suikastci')name='shadowCut';""")
edit("   ctx.translate(x,y0+(ramPose?.earthDepth||0)*px);\n   if(recoil){","""   ctx.translate(x,y0+(ramPose?.earthDepth||0)*px);
   if(ramPose?.shadowSquash){
     const foot=feet*scale;
     ctx.translate(0,foot);
     ctx.rotate(-direction*ramPose.shadowTilt);
     ctx.scale(1+ramPose.shadowSquash*.24,1-ramPose.shadowSquash);
     ctx.translate(0,-foot);
   }
   if(recoil){""")
edit("AF285_DEFS.af37_golge_suikastci={","""const afM08DashContact=new WeakSet();
AF285_DEFS.af37_golge_suikastci={""")
edit("""    const soft=af323IsShooter(t)||af329Role(t.heroType)==='support';
    af285Dmg(u,t,u.atk*(soft?1.5:1.2),true,'#e6c8ff');""","""    const soft=af323IsShooter(t)||af329Role(t.heroType)==='support';
    afM08DashContact.add(c);
    af285Dmg(u,t,u.atk*(soft?1.5:1.2),true,'#e6c8ff');""")
edit("""  pose(s,p){
    if(s===AF285_WIND)return {dy:.05*af285Ease(p),tau:-1+.95*p};
    if(s===AF285_CAST)return {dy:.02,tau:p*.5};
    return {dy:.02*(1-p),tau:.5+.5*p};
  },
  vis:{wind:'shadow_crouch',cast:null,rec:null}""","""  pose(s,p,u){
    if(u._afBattleGhost)return null;
    if(s===AF285_WIND){
      const weight=af285Ease(p);
      return {state:'attack',frame:0,ramPose:{shadowSquash:.24*weight,shadowTilt:.12*weight}};
    }
    // Cast does not move the visible body ahead of the actual movement/impact.
    if(s===AF285_CAST)return {state:'attack',frame:1,
      ramPose:{shadowSquash:.24*(1-p)+.16*p,shadowTilt:.12*(1-p)}};
    const c=u._af285C;
    if(!c||!afM08DashContact.has(c))return {state:'idle',frame:0};
    return {state:'attack',frame:p<.23?3:p<.48?4:p<.69?5:p<.85?6:7};
  },
  vis:{wind:'shadow_crouch',cast:null,rec:null}""")
back=s
for b,a in reversed(undo):
 assert back.count(b)==1
 back=back.replace(b,a,1)
assert back.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
