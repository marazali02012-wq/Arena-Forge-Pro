#!/usr/bin/env python3
"""Keep rapid rematches warm; purge only per-rig WebGL resources on settled battle exits."""
from pathlib import Path
import sys,hashlib
src,dst=map(Path,sys.argv[1:3])
code=src.read_bytes()
assert hashlib.sha256(code).hexdigest()=='7f5df7255ff7042a404fe3d3081e886e9acee9221605281116e1fd574cb6baac'
def put(a,b,n=1):
 global code
 assert code.count(a)==n,(a[:80],code.count(a))
 code=code.replace(a,b)
marker=b'function glKind(K){'
put(marker,b"""function releaseIdleRigGpu(){
  const activeGl=gl,gen=glGen;
  for(const K of Object.values(kinds)){
    if(activeGl&&K.glGen===gen){
      if(K.tex)activeGl.deleteTexture(K.tex);
      if(K.vbo)activeGl.deleteBuffer(K.vbo);
      if(K.ibo)activeGl.deleteBuffer(K.ibo);
    }
    K.tex=null;K.vbo=null;K.ibo=null;K.glGen=-1;
  }
}
"""+marker)
put(b'return {RIGS,STYLE,register,get,kinds,newState,',b'return {RIGS,STYLE,register,get,kinds,newState,releaseIdleRigGpu,')
marker=b'function af274ExitBattle(){'
put(marker,b"""let afRigGpuIdleTimer=0;
function afQueueRigGpuIdleRelease(){
  if(afRigGpuIdleTimer)clearTimeout(afRigGpuIdleTimer);
  afRigGpuIdleTimer=setTimeout(()=>{
    afRigGpuIdleTimer=0;
    // A quick return to any active battle must keep its prepared GPU objects.
    if(!playing)AF321.releaseIdleRigGpu();
  },12000);
}
"""+marker)
put(b'window.AFNewMinions?.releaseHD?.();',b'window.AFNewMinions?.releaseHD?.();afQueueRigGpuIdleRelease();',3)
dst.write_bytes(code)
print(hashlib.sha256(code).hexdigest())
