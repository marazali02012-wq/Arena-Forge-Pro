"""Experimental exact transparent-UV triangle culling, M10/M11 CPU only."""
from pathlib import Path
import sys,hashlib,re,subprocess,os
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='64fbc0db644eefba2d8f538859310cb736f4418ae49be5058a89a80f9726e59d'
EDITS=[(b'function af318SkinBake(K,M,V,cl,old){',b'''// Only skip a triangle when every possible nearest-neighbor texel has alpha <2.
// Weak texture/mesh keys prevent a second strong atlas cache.
const afMeleeAlphaMasks=new WeakMap();
function afMeleeAlphaMask(K,tex){
 if(K.name!=='af37_kizil_duellocu'&&K.name!=='af37_dovus_ustasi')return null;
 let meshes=afMeleeAlphaMasks.get(tex);if(!meshes){meshes=new WeakMap();afMeleeAlphaMasks.set(tex,meshes);}
 const mesh=K.mesh;let mask=meshes.get(mesh);if(mask)return mask;
 const D=mesh.data,I=mesh.index;mask=new Uint8Array(I.length/3);
 for(let i=0;i<I.length;i+=3){
   const a=I[i]*13,b=I[i+1]*13,c=I[i+2]*13;
   const x=[D[a+2]*512,D[b+2]*512,D[c+2]*512],y=[D[a+3]*256,D[b+3]*256,D[c+3]*256];
   if(!x.every(Number.isInteger)||!y.every(Number.isInteger))continue;
   // Accepted barycentric tolerance permits <.016 texel beyond the UV hull.
   // Mesh UV vertices are integer texels. A <.016 extension cannot cross
   // a nearest-neighbor rounding threshold; preserve original clamping.
   const x0=Math.max(0,Math.min(511,Math.round(Math.min(...x))-1)),x1=Math.max(0,Math.min(511,Math.round(Math.max(...x))-1));
   const y0=Math.max(0,Math.min(255,Math.round(Math.min(...y))-1)),y1=Math.max(0,Math.min(255,Math.round(Math.max(...y))-1));
   let visible=false;
   for(let j=y0;j<=y1&&!visible;j++)for(let k=x0;k<=x1;k++)if(tex[(j*512+k)*4+3]>=2){visible=true;break;}
   if(!visible)mask[i/3]=1;
 }
 meshes.set(mesh,mask);return mask;
}
function af318SkinBake(K,M,V,cl,old){'''),(b' const im=new ImageData(out,w,h),tex=af318SkinTexture(K);\n for(let i=0;i<I.length;i+=3){',b' const im=new ImageData(out,w,h),tex=af318SkinTexture(K),skip=afMeleeAlphaMask(K,tex);\n for(let i=0;i<I.length;i+=3){\n   if(skip&&skip[i/3])continue;')]
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1;s=s.replace(a,b,1)
 return s
if __name__=='__main__':
 s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
 out=apply(s,EDITS);assert apply(out,[(b,a) for a,b in EDITS[::-1]])==s
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in [s,out]];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[29]
 subprocess.run(['node','--check'],input=b[29][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
 print(sha(out),len(out),changed,'reverse PASS')
