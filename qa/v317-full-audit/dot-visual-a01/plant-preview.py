"""A01-only, lower-leg render projection test. Strictly isolated QA candidate."""
from pathlib import Path
from hashlib import sha256
import sys
src,dst=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='cdd098db65458ef2fcafc738a71d77e5470aa4d61cc7417119816bbb2e960111' and not dst.exists()
s=raw
edits=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
 edits.append((a,b))
edit(b'candidateAtlas=null, extraPose=null) {',b'candidateAtlas=null, extraPose=null, plantPx=0) {')
anchor=b'   else if(candidateAtlas){'
edit(anchor,b'''   else if(plantPx && type==='afn_gece_yirticisi' && state==='walk' && qaA01IdleCell===160){
     const sc=qaA01IdleCell, ox=col*sc, oy=row*sc;
     const foot=feet*scale, cut=Math.max(1,Math.min(sc-1,Math.floor((foot-px*.31)/size*sc)));
     const edge=cut*size/sc, shear=direction*plantPx/Math.max(1,foot-edge);
     ctx.drawImage(img,ox,oy,sc,cut,-size*.5,0,size,edge);
     ctx.save();ctx.transform(1,0,shear,1,-shear*edge,0);
     ctx.drawImage(img,ox,oy+cut,sc,sc-cut,-size*.5,edge,size,size-edge);
     ctx.restore();
   }
'''+anchor)
anchor=b"   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,state==='attack'?candidateAtlas:null,extraPose);"
edit(anchor,b"""   let a01PlantPx=0;
   if(type==='afn_gece_yirticisi' && state==='walk' && !extraPose && !u._afBattleGhost){
     const k=frame+'|'+facing+'|'+u.lane;
     if(st.a01PlantKey!==k || !Number.isFinite(st.a01PlantX) || Math.abs(x-st.a01PlantX)>14){
       st.a01PlantKey=k;st.a01PlantX=x;
     }
     a01PlantPx=Math.max(-4.5,Math.min(4.5,x-st.a01PlantX));
   } else if(type==='afn_gece_yirticisi'){
     st.a01PlantKey=null;
   }
"""+anchor.replace(b"null,extraPose);",b"null,extraPose,a01PlantPx);"))
rev=s
for a,b in reversed(edits):
 assert rev.count(b)==1
 rev=rev.replace(b,a)
assert rev==raw
dst.write_bytes(s);print(sha256(s).hexdigest(),'byte exact reverse PASS, cap 4.5 CSS pixels')
