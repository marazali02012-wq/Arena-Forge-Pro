// One separation per frame; one compact cache per source rig, no 7-entry churn.
const af317BowParts=new WeakMap();
let afBulkCanvasBudget=1;
function af317BowMakeParts(K,art){
 const cached=af317BowParts.get(K);if(cached?.art===art)return cached;
 if(afBulkCanvasBudget<=0)return null;
 afBulkCanvasBudget--;
 const make=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h});
 const body=make(256,256),g=body.getContext('2d',{willReadFrequently:true});
 g.drawImage(art,0,0,256,256,0,0,256,256);
 const im=g.getImageData(0,0,256,256),src=im.data,bones=[UA[0],FA[0],UA[1],FA[1],WP[0],WP[1]],labels=new Uint8Array(65536);
 const boxes=bones.map(bone=>({bone,l:256,t:256,r:0,b:0,count:0}));
 const b=K.meta.b;
 for(let y=Math.max(0,b.y|0);y<Math.min(256,Math.ceil(b.y+b.h));y++)for(let x=Math.max(0,b.x|0);x<Math.min(256,Math.ceil(b.x+b.w));x++){
  const q=y*256+x;if(!src[q*4+3])continue;
  const ws=[0,0,0,0,0,0],w=weightsAt(K.rig,x+.5,y+.5);
  for(let j=0;j<4;j++){const k=bones.indexOf(w[j]);if(k>=0)ws[k]+=w[4+j];}
  const max=Math.max(...ws);if(max<.50)continue;
  const k=ws.indexOf(max),a=boxes[k];labels[q]=k+1;
  a.l=Math.min(a.l,x);a.t=Math.min(a.t,y);a.r=Math.max(a.r,x+1);a.b=Math.max(a.b,y+1);a.count++;
 }
 const parts=[];
 boxes.forEach((a,k)=>{
  if(!a.count)return;
  const img=make(a.r-a.l,a.b-a.t),gc=img.getContext('2d'),buf=gc.createImageData(img.width,img.height);
  for(let y=a.t;y<a.b;y++)for(let x=a.l;x<a.r;x++){
    const q=y*256+x;if(labels[q]!==k+1)continue;
    const i=q*4,j=((y-a.t)*img.width+(x-a.l))*4;
    buf.data.set(src.subarray(i,i+4),j);src[i+3]=0;
  }
  gc.putImageData(buf,0,0);parts.push({img,bone:a.bone,x:a.l,y:a.t,count:a.count});
 });
 g.putImageData(im,0,0);
 const entry={art,body,parts};af317BowParts.set(K,entry);return entry;
}
