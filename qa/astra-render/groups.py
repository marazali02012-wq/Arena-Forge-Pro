"""Isolated render edits on top of Astra QA. Write only to a new file."""
from hashlib import sha256
from pathlib import Path
import sys

LOCAL = "7aac0af85d48a5a9571c9debda8ca195b3ae4c02166fe746aadcc80a02078fdb"
COMBINED = "3983bbafaa295721fc36d684b2c75bcd771d699428b01379f1e90356453da476"

GROUPS = {
    "layers": [
        ("const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);",
         """// Submit preceding rigs before painting the next foreground atlas.
  if(AF321.queueLength()){af321Flush();AF321.begin();}
  const sprite=window.AFNewMinions.draw(u,ctx,elapsed,x,y,px);"""),
    ],
    "effects": [
        ("if(st.tau!==null&&st.tau>-.24&&st.tau<.32&&",
         "if((!st.trail.length||st.trail[st.trail.length-1][2]!==t)&&st.tau!==null&&st.tau>-.24&&st.tau<.32&&"),
        ("if(st.fxHits!==undefined&&!shooter){",
         "if(st.fxHits!==undefined&&(u._afHits||0)>st.fxHits&&!shooter){"),
    ],
    "queue": [
        ("function push(K,M,V,alpha,flash,cl,outline){const m=new Float32Array(M);",
         """// Keep pose snapshots independent until the batch is submitted.
const poseBuffers=[];
function push(K,M,V,alpha,flash,cl,outline){
  const i=queue.length;
  let m=poseBuffers[i];
  if(!m||m.length!==M.length){
    m=new Float32Array(M.length);
    if(i<96)poseBuffers[i]=m;
  }
  m.set(M);"""),
    ],
    "decode": [
        ("const want=t=>{if(t&&!AFP296_PRE.has(t)&&M.has(t)){AFP296_PRE.add(t);try{M.preload(t,true);}catch(_){}}};",
         """// Unplayed cards only need idle art. Active units request full clips on first draw.
  const want=t=>{if(t&&!AFP296_PRE.has(t)&&M.has(t)){try{M.preload(t,false);AFP296_PRE.add(t);}catch(_){}}};"""),
        ("for(const u of units)want(u.heroType);", "// Active units are handled by AFNewMinions.draw."),
    ],
    "entry": [
        ("lastPresentedFrame=last;if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=requestAnimationFrame(tick);af35EndMatchSetup();",
         """lastPresentedFrame=last;if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=requestAnimationFrame(tick);af35EndMatchSetup();
  // A paused or throttled first tick must not leave the scene behind the entry guard.
  if(playing&&!window.__AFPBattleSceneFrameReady&&gameMode!=='echo'){
    try{drawBackground();}catch(e){console.warn('Arena first paint',e);}
  }"""),
    ],
}

def build(source, names):
    if sha256(source).hexdigest() not in {LOCAL, COMBINED}:
        raise ValueError("Unknown QA input")
    result = source
    applied = []
    for name in names:
        for a,b in GROUPS[name]:
            old,new = a.encode(),b.encode()
            if result.count(old)!=1 or new in result:
                raise ValueError((name,a))
            result = result.replace(old,new)
            applied.append((old,new))
    restored=result
    for old,new in reversed(applied):
        restored=restored.replace(new,old)
    if restored!=source:
        raise ValueError("Reverse mismatch")
    return result

if __name__=="__main__":
    result=build(Path(sys.argv[1]).read_bytes(),sys.argv[3:] or GROUPS)
    with open(sys.argv[2],"xb") as out:
        out.write(result)
