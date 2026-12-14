'use strict';
// Offline raster of cached body + live rigid weapon, using actual AF321 pose/bake.
const fs=require('node:fs'),a=require('node:assert/strict'),path=require('node:path');let pixels,clock=0;
Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};
global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=path.resolve(process.argv[2]),A=require(path.join(root,'old.cjs')),ids=['af37_kizil_duellocu','af37_dovus_ustasi'],boxes=[[142,146,229,208],[144,81,202,181]],report=[],images=[];
const W=256,H=256,O=48; // fixed raster plane (negative coordinates allowed)
const fresh=()=>new Uint8ClampedArray(W*H*4);
function blit(dst,b){for(let y=0;y<b.canvas.height;y++)for(let x=0;x<b.canvas.width;x++){
 const sx=x+b.x0+O,sy=y+b.y0+O,j=(y*b.canvas.width+x)*4,alpha=b.canvas.rgba[j+3];if(!alpha)continue;
 a(sx>=0&&sx<W&&sy>=0&&sy<H,'raster clipping');const d=(sy*W+sx)*4,back=dst[d+3]*(1-alpha/255),z=alpha+back;
 for(let c=0;c<3;c++)dst[d+c]=(b.canvas.rgba[j+c]*alpha+dst[d+c]*back)/z;dst[d+3]=z;
}return dst;}
const combine=(...layers)=>layers.reduce(blit,fresh());
function diff(x,y){let sum=0,changed=0;for(let i=0;i<x.length;i+=4){let e=Math.abs(x[i+3]-y[i+3]);for(let j=0;j<3;j++)e+=Math.abs(x[i+j]*x[i+3]-y[i+j]*y[i+3])/255;sum+=e;changed+=+(e>2);}return {sum,changed};}
function subMesh(K,indices,body){const orig=K.mesh,unique=[...new Set(indices)],map=new Map(unique.map((x,i)=>[x,i])),d=new Float32Array(unique.length*13);unique.forEach((v,i)=>d.set(orig.data.subarray(v*13,v*13+13),i*13));return {...K,mesh:{data:d,index:Uint16Array.from(indices,v=>map.get(v)),bodyCount:body?indices.length:0,count:indices.length,nv:unique.length}};}
function contact(body,weapon,hand,q){let b=0,w=0,overlap=0,near=Infinity;const px=hand[0]*q,py=hand[1]*q,r=8*q+1;
 const lookup=(z,x,y)=>{const xx=x-z.x0,yy=y-z.y0;return xx>=0&&yy>=0&&xx<z.canvas.width&&yy<z.canvas.height?z.canvas.rgba[(yy*z.canvas.width+xx)*4+3]:0};
 const bp=[],wp=[];for(let y=Math.floor(py-r);y<=Math.ceil(py+r);y++)for(let x=Math.floor(px-r);x<=Math.ceil(px+r);x++){if(Math.hypot(x+.5-px,y+.5-py)>r)continue;const B=lookup(body,x,y)>=64,S=lookup(weapon,x,y)>=64;if(B){b++;bp.push([x,y]);}if(S){w++;wp.push([x,y]);}if(B&&S)overlap++;}
 for(const p of bp)for(const s of wp)near=Math.min(near,Math.hypot(p[0]-s[0],p[1]-s[1]));return {b,w,overlap,near:Number.isFinite(near)?near:null};}
// Keep stock scheduler unchanged; offline projection only on active stale draws.
const models=ids.map((id,j)=>{const raw=fs.readFileSync(path.join(root,id+'.rgba')),split=fs.readFileSync(path.join(root,id+'.split.rgba'));const make=(tex,box)=>{pixels=tex;const rig=JSON.parse(JSON.stringify(A.RIGS[id]));if(box)rig.w[0].box=box;const K={name:id,rig,img:{complete:true,naturalWidth:512,naturalHeight:256}};A.build(K);A.af318SkinTexture(K);return K;};const stock=make(raw),sep=make(split,boxes[j]);const m=sep.mesh,body=subMesh(sep,m.index.subarray(0,m.bodyCount),true),weapon=subMesh(sep,m.index.subarray(m.bodyCount),false);pixels=split;A.af318SkinTexture(body);A.af318SkinTexture(weapon);return {stock,body,weapon,raw,split};});
for(const n of [10,20,30,50])for(const width of [740,800]){
 const actors=Array.from({length:n},(_,i)=>{const st=A.newState();st.stunPh=.5+i*.01;return {heroType:ids[i%2],hp:100,lane:i%3,_afHits:0,_af321:st,i,facing:i%4<2?1:-1,lastBake:-1,lastHand:null,lastBody:null};});
 const sums={n,width,bakes:0,cold:0,draws:0,maxBakes:0,byId:ids.map(id=>({id,attack:0,fresh:0,stale:0,better:0,worse:0,equal:0,oldErr:0,newErr:0,contactGap:0,maxLag:0,bodyBakeNs:0,weaponBakeNs:0,overlayCalls:0,control:0}))};
 for(let f=0;f<90;f++){
  const t=f/30;clock=1000+t*1000;A.af318SkinBegin(actors);const begin=A.diag.cpuSkinBakes||0;
  for(const u of actors){const {i,facing}=u,{stock:K,body,weapon,raw,split}=models[i%2],st=u._af321,active=i%3!==0,age=((f+i*3)%30)/30;let P=null,phase=0;
   if(active){if(age<.30){phase=1;P={s:1,p:age/.30};}else if(age<.46){phase=2;P={s:2,p:(age-.30)/.16};}else if(age<.70){phase=3;P={s:3,p:(age-.46)/.24};}}
   u._af285S=phase;u._af285A=phase?t-age:0;st.lastT=t;const pxCss=width===740?45:49,k=pxCss/K.Hs,X=width*(.16+.68*(i+1)/(n+1));
   const M=Float32Array.from(A.pose(K,st,{t,dt:f?1/30:0,X,facing,vCss:48,pxCss,k,eng:active,cd:1,period:1,hits:0,hitAt:-9,flash:0,hp:100,stun:false,ranged:false,flight:0,dead:false,deathT:0,cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(u,P,t)})),V=A.view(K,X,100+u.lane*55,k,facing*K.rig.f),cl=[st.P.cx,st.P.cy],hand=A.bonePoint(K,M,A.BONES.FA[1],...K.rig.hR,[1,0,0,1,0,0]),q=Math.max(.32,Math.min(.82,Math.abs(V[3])*1.65));
   let draw=null;const ctx={globalAlpha:1,save(){},restore(){},translate(x,y){a(Math.abs(x-V[4])<1e-6&&Math.abs(y-V[5])<1e-6);},scale(x,y){a(Math.abs(x-V[0]/q)<1e-6&&Math.abs(y-V[3]/q)<1e-6);},drawImage(canvas,x0,y0){draw={canvas,x0,y0,q};}};
   const b=A.diag.cpuSkinBakes||0;pixels=raw;const handled=A.skin2D(ctx,K,M,V,1,null,null,u,cl);sums.draws++;const g=sums.byId[i%2];
   if((A.diag.cpuSkinBakes||0)>b){u.lastBake=f;u.lastHand=hand;pixels=split;const t0=process.hrtime.bigint();u.lastBody=A.af318SkinBake(body,M,V,cl,u.lastBody);g.bodyBakeNs+=Number(process.hrtime.bigint()-t0);a(u.lastBody);}
   if(!handled){sums.cold++;continue;}a(draw&&u.lastBody&&u.lastBake>=0);if(f<20)continue;
   if(!active){g.control++;continue;}if(!phase)continue;g.attack++;if(f===u.lastBake){g.fresh++;continue;}g.stale++;g.maxLag=Math.max(g.maxLag,f-u.lastBake);
   const m=Float32Array.from(M),o=A.BONES.WP[1]*6;m[o+4]+=u.lastHand[0]-hand[0];m[o+5]+=u.lastHand[1]-hand[1];pixels=split;const t0=process.hrtime.bigint(),L=A.af318SkinBake(weapon,m,V,cl,null);g.weaponBakeNs+=Number(process.hrtime.bigint()-t0);g.overlayCalls++;a(L);const C=contact(u.lastBody,L,u.lastHand,L.q);g.contactGap+=+(C.near===null||C.near>1.5);
   pixels=raw;const F=A.af318SkinBake(K,M,V,cl,null);a(F);const target=combine(F),old=diff(combine(draw),target),now=diff(combine(u.lastBody,L),target);g.oldErr+=old.sum;g.newErr+=now.sum;g.better+=+(now.sum<old.sum-1);g.worse+=+(now.sum>old.sum+1);g.equal+=+(Math.abs(now.sum-old.sum)<=1);
  }
  const bakes=(A.diag.cpuSkinBakes||0)-begin;a(bakes<=4);sums.bakes+=bakes;sums.maxBakes=Math.max(sums.maxBakes,bakes);
 }
 report.push(sums);
}
console.log(JSON.stringify({report,scope:'actual stock scheduler with fixed clock, actual cached original draw and offline split body/live WP raster only for stale special; no actual runtime overlay or Android FPS'},null,2));
