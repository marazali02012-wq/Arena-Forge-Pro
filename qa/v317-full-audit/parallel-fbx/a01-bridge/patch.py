"""A01 renderer experiment only: recover the upper silhouette over the first 96 ms of a walking attack; lower pixels and source unchanged."""
from pathlib import Path
from hashlib import sha256
import sys
src, dest, expected=sys.argv[1:]
h=lambda b:sha256(b).hexdigest()
old=doc=Path(src).read_bytes()
assert h(old)==expected
pairs=[
 (b'candidateAtlas=null, extraPose=null, pawFrame=0) {',b'candidateAtlas=null, extraPose=null, pawFrame=0, bridge=0) {'),
 (b"""   else if(type==='afn_gece_yirticisi' && state!=='death' && img.naturalWidth===960 && img.naturalHeight===480) ctx.drawImage(img,col*240,row*240,240,240,-size*.5,0,size,size);""",b"""   else if(type==='afn_gece_yirticisi' && state!=='death' && img.naturalWidth===960 && img.naturalHeight===480) {
     const sx=col*240,sy=row*240;
     if(bridge>0&&(state==='attack'||state==='skill')){
       const cut=144, dstCut=size*cut/240, dstSquash=dstCut*(1-bridge);
       ctx.drawImage(img,sx,sy,240,cut,-size*.5,dstCut-dstSquash,size,dstSquash);
       ctx.drawImage(img,sx,sy+cut,240,240-cut,-size*.5,dstCut,size,size-dstCut);
     }else ctx.drawImage(img,sx,sy,240,240,-size*.5,0,size,size);
   }"""),
 (b"""   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,state==='attack'?candidateAtlas:null,extraPose,pawFrame);""",b"""   let bridge=0;
   if(type==='afn_gece_yirticisi'&&!u._afBattleGhost){
     const entering=state==='attack'||state==='skill';
     if(entering&&st.a01LastState==='walk')st.a01BridgeAt=now;
     if(!entering)st.a01BridgeAt=undefined;
     const d=now-st.a01BridgeAt;
     if(entering&&d>=0&&d<.096)bridge=.14*(1-d/.096);
     st.a01LastState=state;
   }
   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,state==='attack'?candidateAtlas:null,extraPose,pawFrame,bridge);""")
]
for a,b in pairs:
    assert doc.count(a)==1,a
    doc=doc.replace(a,b,1)
out=doc
for a,b in reversed(pairs):
    assert doc.count(b)==1,b
    doc=doc.replace(b,a,1)
assert doc==old
with Path(dest).open('xb') as f:f.write(out)
print(h(out))
