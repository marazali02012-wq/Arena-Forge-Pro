"""Private V328 M16/M17 context-event guard, exact common source only."""
from pathlib import Path
import sys,hashlib,re,subprocess,os,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='4f9539d01daa7c4677de4b3acbdd00076fd63fffda1a4effef8790027052d7f6'
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
old=b"canvas.addEventListener('contextrestored',()=>{\n  battlefieldCacheCanvas=null;battlefieldCacheKey='';\n  ctx.setTransform(DPR,0,0,DPR,0,0);\n  if(playing&&window.__AFPBattleSceneFrameReady)draw(0);\n});"
new=b"""let afA1314ContextRepaint=false;
canvas.addEventListener('contextrestored',()=>{
  battlefieldCacheCanvas=null;battlefieldCacheKey='';
  ctx.setTransform(DPR,0,0,DPR,0,0);
  if(playing&&window.__AFPBattleSceneFrameReady){
    const prior=afA1314ContextRepaint;afA1314ContextRepaint=true;
    try{draw(0)}finally{afA1314ContextRepaint=prior}
  }
});"""
assert s.count(old)==1;edits=[(old,new)]
for k in [13,14]:
 start=b'function afA%dDraw('%k;i=s.index(start);j=s.index(b'\n}',i)+2;f=s[i:j];g=f
 # A context projection with different y/scale must also use temporary state.
 a=b'st.drawScreenX!==x){'
 b=b"(st.drawScreenX!==x||(afA1314ContextRepaint&&st.restoreWalkTime===elapsed&&(st.restoreWalkY!==y||st.restoreWalkPx!==px)))){"
 assert g.count(a)==1;g=g.replace(a,b)
 # Preserve the existing ordinary projection and walk guard. Only a context event may veto the cached walk.
 a=b' const moving=advanced||(d===0&&st.lane===u.lane&&st.walkAt===elapsed&&st.walkFacing===facing&&st.walkScreenX===x);'
 b=a.replace(b'const moving',b'let moving')+b'''
 if(afA1314ContextRepaint&&!advanced){
  moving=st.restoreWalkTime===elapsed&&st.restoreWalkWorldX===u.x&&st.restoreWalkLane===u.lane&&st.restoreWalkHp===u.hp&&st.restoreWalkX===x&&st.restoreWalkY===y&&st.restoreWalkPx===px&&st.restoreWalkFacing===facing&&(u.stunUntil||0)<=elapsed;
 }'''
 assert g.count(a)==1;g=g.replace(a,b)
 a=b' const box=afA%dBounds[frame],'%k
 b=b''' // Save the actual walk receipt, not the lower-priority movement decision.
 if(key==='walk'){st.restoreWalkTime=elapsed;st.restoreWalkWorldX=u.x;st.restoreWalkLane=u.lane;st.restoreWalkHp=u.hp;st.restoreWalkX=x;st.restoreWalkY=y;st.restoreWalkPx=px;st.restoreWalkFacing=facing;}
 else st.restoreWalkTime=null;
'''+a
 assert g.count(a)==1;g=g.replace(a,b);edits.append((f,g))

def apply(raw,edits):
 for a,b in edits:
  assert raw.count(a)==1;raw=raw.replace(a,b,1)
 return raw
out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
if len(sys.argv)>2:
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps({'base':BASE,'candidate':sha(out),'bytes':len(out),'changed':changed,'reverse':True}))
