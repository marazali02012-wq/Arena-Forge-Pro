// V310 bow clip archive: KayKit CC0, source frame 14 is release. No gameplay write.
const af317BowKeys=__EXACT_KEYS__;
function af317BowSample(q){
 const [a,b,t]=interpKeys(af317BowKeys,q);
 return a.map((v,i)=>lerp(v,b[i],t));
}
const af317BowParts=new WeakMap();
function af317BowMakeParts(K,art){
 let entry=af317BowParts.get(K);
 if(entry?.art===art)return entry;
 const make=()=>Object.assign(document.createElement('canvas'),{width:256,height:256});
 const body=make(),g=body.getContext('2d',{willReadFrequently:true});
 g.drawImage(art,0,0,256,256,0,0,256,256);
 const im=g.getImageData(0,0,256,256),src=im.data,bones=[UA[0],FA[0],UA[1],FA[1],WP[0],WP[1]];
 const parts=bones.map(bone=>{const img=make(),g=img.getContext('2d');return {bone,img,g,im:g.createImageData(256,256),count:0};});
 const b=K.meta.b;
 for(let y=Math.max(0,b.y|0);y<Math.min(256,Math.ceil(b.y+b.h));y++)for(let x=Math.max(0,b.x|0);x<Math.min(256,Math.ceil(b.x+b.w));x++){
   const off=(y*256+x)*4;if(!src[off+3])continue;
   const w=weightsAt(K.rig,x+.5,y+.5);
   const weights=[0,0,0,0,0,0];
   for(let j=0;j<4;j++){const q=w[j],slot=bones.indexOf(q);if(slot>=0)weights[slot]+=w[4+j];}
   const max=Math.max(...weights);if(max<.50)continue;
   const part=parts[weights.indexOf(max)];
   part.im.data.set(src.subarray(off,off+4),off);src[off+3]=0;part.count++;
 }
 for(const p of parts)p.g.putImageData(p.im,0,0);
 g.putImageData(im,0,0);
 entry={art,body,parts};af317BowParts.set(K,entry);
 return entry;
}
function af317BowCanvas(ctx,K,M,V,alpha,flash,outline,lowCanvas){
 if(K.name!=='af37_orman_okcu'||K.img.naturalWidth!==512||K.img.naturalHeight!==256)return false;
 const arena=window.__AFP_TROPHY_ARENA_VIBRANCE===true;
 const tint=arena&&lowCanvas&&('filter' in ctx)?afArenaTintSheet(K.img):null;
 const art=tint||K.img,s=af317BowMakeParts(K,art);
 if(!s.parts.some(p=>p.count>18))return false;
 ctx.save();try{
  ctx.globalAlpha*=alpha;
  if('filter' in ctx)ctx.filter=arena&&!tint?afArenaTintFilter:'none';
  const tr=ctx.getTransform(),T=(bone)=>{const i=bone*6;ctx.setTransform(tr);ctx.transform(V[0]*M[i],V[3]*M[i+1],V[0]*M[i+2],V[3]*M[i+3],V[0]*M[i+4]+V[4],V[3]*M[i+5]+V[5]);};
  if(outline){ctx.shadowColor='rgba('+Math.round(outline[0]*255)+','+Math.round(outline[1]*255)+','+Math.round(outline[2]*255)+','+outline[3]+')';ctx.shadowBlur=1.25;}
  T(CHEST);ctx.drawImage(s.body,0,0);
  for(const p of s.parts){if(!p.count)continue;T(p.bone);ctx.drawImage(p.img,0,0);}
  for(const it of K.items){
    const box=K.rig.w.find(w=>w.h===(it.side?'R':'L')&&w.box)?.box;
    if(!box)continue;
    const [x,y,r,b]=box;T(WP[it.side]);ctx.drawImage(art,256+x,y,r-x,b-y,x,y,r-x,b-y);
  }
 }finally{ctx.restore();}
 return true;
}
