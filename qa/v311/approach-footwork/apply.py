"""Keep the existing lower-leg sprite deformation during pre-contact wind-up."""
import hashlib
import sys
from pathlib import Path

src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='c49e8dce28f80b85754f8ffeb0d36d45069311b0406aa6658fcb9f13941a4def'
def replace(old,new):
    global src
    old,new=old.encode(),new.encode()
    assert src.count(old)==1,old
    src=src.replace(old,new)
replace("function push(K,M,V,alpha,flash,cl,outline){const m=new Float32Array(M);queue.push({K,M:m,V,alpha,flash:flash||null,cl:cl||null,outline:outline||null});}",
        "function push(K,M,V,alpha,flash,cl,outline,stride=0){const m=new Float32Array(M);queue.push({K,M:m,V,alpha,flash:flash||null,cl:cl||null,outline:outline||null,stride});}")
replace("try{draw2D(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline);drawn++;}",
        "try{draw2D(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline,q.stride);drawn++;}")
replace("""  if(AF321.hasGL()&&af321Mode==='gl')AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline);
  else AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline,(!u._afBattleGhost&&!eng&&!stun)?Math.min(1,(u.animMove||0)*1.4)*st.wW:0);""",
        """  // Predicted wind-up sets eng before a real stop; moving feet must not snap to the rigid sprite.
  const fallbackStride=(!u._afBattleGhost&&!u._afEng&&!stun)?Math.min(1,(u.animMove||0)*1.4)*st.wW:0;
  if(AF321.hasGL()&&af321Mode==='gl')AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline,fallbackStride);
  else AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline,fallbackStride);""")
Path(sys.argv[2]).write_bytes(src)
