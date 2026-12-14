"""M03 bow seam guard on exact V328 common private candidate; preserve global phase scheduler."""
from pathlib import Path
import hashlib,json,os,re,subprocess,sys
sha=lambda s:hashlib.sha256(s).hexdigest()
BASE='8aebbf54fcb4c9e02d9d7ea8cfa05b1a3de7b2997a4c4b5ad87f266ecb862250'
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
edits=[
(b'function af318SkinDraw(ctx,K,M,V,alpha,flash,outline,key,cl){',b'function af318SkinDraw(ctx,K,M,V,alpha,flash,outline,key,cl,lowCanvas=false){'),
(b' const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane||\n   e.poseState!==st',b''' const bowKey=K.name==='af37_orman_okcu';
 const bowLive=bowKey&&(st?.P?.m03Grip||e?.bowActive);
 const bow=bowKey?muzzlePoint(K,M,[V[0],0,0,V[3],0,0]):null;
 const bowMismatch=!!(bowLive&&e&&(!e.bow||Math.hypot(bow[0]-e.bow[0],bow[1]-e.bow[1])>2));
 const changed=!e||bowMismatch||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane||
   e.poseState!==st'''),
(b'     e.phase=phase;e.side=side;e.planted=!!walking;',b'     e.phase=phase;e.side=side;e.planted=!!walking;\n     if(bowKey){e.bow=bow;e.bowActive=!!st?.P?.m03Grip;}'),
(b' if(!e)return false;\n // Only compensate short holds',b''' if(!e)return false;
 if(bowMismatch&&e.bow!==bow&&st?.P?.m03Grip&&K.img.naturalWidth===512&&K.img.naturalHeight===256){
   // A stale bow layer beats the chest-only cold fallback. Peek only;
   // never build the separated parts or the arena tint on this path.
   const tint=window.__AFP_TROPHY_ARENA_VIBRANCE===true&&lowCanvas&&('filter' in ctx);
   const expected=tint?afArenaTintCache.get(K.img)?.sheet:K.img;
   const bowParts=af317BowParts.get(K);
   if(expected?.width!==0&&expected?.height!==0&&expected&&bowParts?.art===expected&&
       bowParts.parts.some(p=>p.count>18))return false;
 }
 // Only compensate short holds'''),
(b'AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy])){}',b'AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy],LOW_POWER_DEVICE)){}')]
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
 return s
out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps({'base':BASE,'candidate':sha(out),'bytes':len(out),'anchors':len(edits),'changed':changed,'reverse':True}))
