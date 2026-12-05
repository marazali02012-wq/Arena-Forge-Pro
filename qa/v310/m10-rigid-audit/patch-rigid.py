from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:]); raw=src.read_bytes(); s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=="55f03a390783f7cdb3d11e6002c305e3039e16f3123126d1dd72c4d11133a1d2"
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a)
 s=s.replace(a,b,1);ed.append((a,b))
e("  const R=K.rig,cv=document.createElement('canvas');cv.width=512;cv.height=256;","  let R=K.rig;const cv=document.createElement('canvas');cv.width=512;cv.height=256;")
needle="""  const bodyMeta=measure(aB);
  if(!bodyMeta)throw new Error('boş gövde görseli');"""
e(needle,needle+"""
  // M10 audit: the real blade pixels were in the skinned body half. Place the
  // distal blade, not the hand/guard, on the original right-hand rigid bone.
  if(K.name==='af37_kizil_duellocu'&&R.w?.length===1&&R.w[0].p.at(-1)?.[0]===224&&R.w[0].h==='R'&&
      !d.some((v,i)=>(i&3)===3&&v&&((i>>2)&511)>=256)){
    const blade=[];
    for(let x=147;x<=228;x++)for(let y=143;y<=205;y++){
      if(y>168+(x-147)*.53||y<144+(x-147)*.40)continue;
      const l=(y*512+x)*4;if(d[l+3])blade.push([x,y,l]);
    }
    if(blade.length>=280&&blade.length<=1500){
      const box=[144,143,230,207];
      for(const [x,y,l] of blade){
        d.set(d.subarray(l,l+4),l+1024);d.fill(0,l,l+4);aB[y*256+x]=0;
      }
      g.putImageData(new ImageData(d,512,256),0,0);K.img=cv;
      R=K.rig={...R,w:[{...R.w[0],box}]};K.m10RigidPixels=blade.length;
    }
  }""")

z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
dst.write_text(s);print(hashlib.sha256(dst.read_bytes()).hexdigest())
