'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),path=require('node:path'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');let pixels,clock=0;
Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};
global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=path.resolve(process.argv[2]),A=require(path.join(root,'old.cjs')),ids=['af37_kizil_duellocu','af37_dovus_ustasi'],boxes=[[142,146,229,208],[144,81,202,181]],report=[];
for(const [j,id] of ids.entries()){
 const tex=[fs.readFileSync(path.join(root,id+'.rgba')),fs.readFileSync(path.join(root,id+'.split.rgba'))];
 const K=tex.map((v,i)=>{pixels=v;const rig=JSON.parse(JSON.stringify(A.RIGS[id]));if(i)rig.w[0].box=boxes[j];const K={name:id,rig,img:{complete:true,naturalWidth:512,naturalHeight:256}};A.build(K);pixels=v;A.af318SkinTexture(K);return K});
 K[1].itemAxis=K[0].itemAxis.map(v=>v&&v.slice());K[1].itemPhi0=K[0].itemPhi0.slice();a(K[1].items.length===1);a(K[0].items.length===0);const r={id,oldAnchor:K[0].anchor,newAnchor:K[1].anchor,oldHs:K[0].Hs,newHs:K[1].Hs,frames:0,pixelEqual:0,poseChanged:0,handMax:0,tipMax:0,images:[]};
 for(const width of [740,800])for(const facing of [-1,1])for(const mode of ['normal','special']){
  const st=K.map(()=>A.newState());st.forEach(s=>s.stunPh=.5);const u=st.map(s=>({heroType:id,hp:100,lane:1,_afHits:0,_af321:s}));
  for(let f=0;f<36;f++){let t=f/30,dt=f?1/30:0,phase=0,P=null;clock=1000+t*1000;
   if(mode==='special'){phase=f<10?1:f<15?2:f<24?3:0;P=phase?{s:phase,p:phase===1?f/10:phase===2?(f-10)/5:(f-15)/9}:null;}
   const rows=K.map((k,i)=>{const s=st[i],v=u[i];v._af285S=phase;v._af285A=phase?.01:0;s.lastT=t;const pxCss=width===740?45:49,scale=pxCss/k.Hs,X=width/2;
    const M=A.pose(k,s,{t,dt,X,facing,vCss:48,pxCss,k:scale,eng:true,cd:Math.max(0,(12-f)/30),period:1,hits:0,hitAt:-9,flash:0,hp:100,stun:false,ranged:false,flight:0,dead:false,deathT:0,cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(v,P,t)}),V=A.view(k,X,200,scale,facing*k.rig.f);
    const hand=A.bonePoint(k,M,A.BONES.FA[1],...k.rig.hR,V),tip=A.tipPoint(k,M,V);pixels=tex[i];const b=A.af318SkinBake(k,M,V,[s.P.cx,s.P.cy],null);a(b);return {M:Array.from(M),V,hand,tip,b};});
   const [x,y]=rows,d=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]);r.frames++;r.handMax=Math.max(r.handMax,d(x.hand,y.hand));r.tipMax=Math.max(r.tipMax,d(x.tip,y.tip));r.poseChanged+=+(JSON.stringify(x.M)!==JSON.stringify(y.M));r.pixelEqual+=+(x.b.canvas.width===y.b.canvas.width&&x.b.canvas.height===y.b.canvas.height&&x.b.x0===y.b.x0&&x.b.y0===y.b.y0&&sha(x.b.canvas.rgba)===sha(y.b.canvas.rgba));
   if(width===800&&facing===1&&[0,6,12,18,24,30].includes(f)){const im=rows.map(({b,V},i)=>{const file=[id,mode,f,i].join('_')+'.rgba';fs.writeFileSync(path.join(root,file),b.canvas.rgba);return {file,w:b.canvas.width,h:b.canvas.height,x0:b.x0,y0:b.y0,q:b.q,V};});r.images.push({mode,f,im});}
  }
 }report.push(r);
}
console.log(JSON.stringify({report,scope:'private visible-pixel split only, actual fresh CPU raster, no cached overlay or native test'},null,2));
