#!/usr/bin/env python3
"""M04 stock-art leap choreography; combat and landing effect untouched."""
from pathlib import Path
import hashlib,sys
a,b=map(Path,sys.argv[1:]);orig=a.read_bytes()
assert hashlib.sha256(orig).hexdigest()=='7baa9ce3fd0df9e4dc313ca8a4aa00bd8e803694acf0b2471a4093639363fff4'
s=orig.decode();rev=[]
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);rev.append((y,x))
edit(' function drawFrame(ctx, type, state, frame, x, y, px, team, alpha, invalid = false, facing = 0) {',
     ' function drawFrame(ctx, type, state, frame, x, y, px, team, alpha, invalid = false, facing = 0, ramPose = null) {')
edit("   if(state !== 'death') {\n     ctx.fillStyle = team === 'ally'", "   if(state !== 'death' && !ramPose?.air) {\n     ctx.fillStyle = team === 'ally'")
edit('   ctx.translate(x, y0);\n   if (((type', '''   ctx.translate(x, y0);
   if(ramPose?.air && ramPose.tilt){
     const pivot=feet*scale-size*.24;
     ctx.translate(0,pivot);ctx.rotate(direction*ramPose.tilt);ctx.translate(0,-pivot);
   }
   if (((type''')
edit("""   { const ab = (!u._afBattleGhost && typeof window.__AF285Pose === 'function') ? window.__AF285Pose(u) : null;
     if (ab && geometry[type][ab.state]) { state = ab.state; frame = Math.max(0, Math.min(7, ab.frame | 0)); } }""","""   const ab = (!u._afBattleGhost && typeof window.__AF285Pose === 'function') ? window.__AF285Pose(u) : null;
   if (ab && geometry[type][ab.state]) { state = ab.state; frame = Math.max(0, Math.min(7, ab.frame | 0)); }""")
edit("   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir);",
     "   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir, ab?.ramPose||null);")
edit("  if(P.pose.state)return {state:P.pose.state,frame:P.pose.frame|0};",
     "  if(P.pose.state)return {state:P.pose.state,frame:P.pose.frame|0,ramPose:P.pose.ramPose||null};")
edit("""  pose(s,p){
    if(s===AF285_WIND)return {dy:.052*p,tau:-1+.8*p};
    if(s===AF285_CAST)return {dy:-.59*Math.sin(Math.PI*p),tau:.08+.44*p};
    return {dy:.022*(1-p),tau:.55+.45*p};
  }""","""  pose(s,p,u){
    if(s===AF285_WIND)return {state:'attack',frame:p<.32?1:p<.66?2:4,dy:0,tau:-1+.8*p};
    if(s===AF285_CAST){
      const travel=u._af285C?.data.travel;
      if(!travel||Math.abs(travel.to-travel.from)<.002)return {state:'attack',frame:4,dy:0};
      const q=Math.max(0,Math.min(1,(elapsed-travel.start)/Math.max(.01,travel.end-travel.start)));
      const tilt=(q<.5?-.22*Math.sin(q*Math.PI*2):.26*Math.sin((q-.5)*Math.PI*2));
      const state=q<.12?'attack':q<.77?'walk':'attack',frame=q<.12?6:q<.42?3:q<.63?4:q<.77?5:4;
      return {state,frame,dy:-.59*Math.sin(Math.PI*q),tau:.08+.44*q,ramPose:{air:q>.035&&q<.965,tilt}};
    }
    return {state:p<.78?'attack':'idle',frame:p<.38?4:p<.62?5:p<.78?7:0,dy:0,tau:.55+.45*p};
  }""")
back=s
for y,x in reversed(rev):
 assert back.count(y)==1;back=back.replace(y,x,1)
assert back.encode()==orig
b.write_bytes(s.encode())
print(hashlib.sha256(b.read_bytes()).hexdigest())
