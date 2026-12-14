'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),path=require('node:path'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');let pixels,clock=0;
Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class {constructor(data,width,height){this.data=data;this.width=width;this.height=height}};
global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=path.resolve(process.argv[2]),report=[];const ids=['af37_kizil_duellocu','af37_dovus_ustasi'];
const ticks=[{t:0,phase:0},{t:.017,phase:1},{t:.033,phase:1},{t:.051,phase:2},{t:.068,phase:3},{t:.085,phase:0}];
for(const version of ['old','new'])for(const fresh of [false,true]){
 const modulePath=path.join(root,version+'.cjs');delete require.cache[require.resolve(modulePath)];const A=require(modulePath);
 for(const id of ids){
  pixels=fs.readFileSync(path.join(root,id+'.rgba'));const K={name:id,rig:A.RIGS[id],img:{complete:true,naturalWidth:512,naturalHeight:256}};A.build(K);a(K.mesh.nv>0);
  for(const width of [740,800])for(const facing of [-1,1]){
   const st=A.newState(),u={heroType:id,hp:100,lane:1,_afHits:0,_af321:st};let paint;
   const ctx={globalAlpha:1,save(){},restore(){},translate(x,y){this.x=x;this.y=y},scale(x,y){this.sx=x;this.sy=y},drawImage(im,x,y){a(im.rgba);paint={rgba:Buffer.from(im.rgba),width:im.width,height:im.height,x0:x,y0:y,x:this.x,y:this.y,sx:this.sx,sy:this.sy}}};
   const pxCss=width===740?45:49,k=pxCss/K.Hs;
   for(let i=0;i<ticks.length;i++){
    const {t,phase}=ticks[i];clock=1000+t*1000;u._af285S=phase;u._af285A=phase?t:0;if(i===2)u._af285A=.017;st.lastT=t;
    const P=phase?{s:phase,p:i===2?.75:.5}:null;
    const env={t,dt:i?t-ticks[i-1].t:0,X:width/2,facing,vCss:0,pxCss,k,eng:false,cd:1,period:1,hits:0,hitAt:-9,flash:0,hp:100,stun:false,ranged:false,flight:0,dead:false,deathT:0,cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(u,P,t)};
    const M=A.pose(K,st,env),V=A.view(K,width/2,200,k,facing*K.rig.f);const drawKey=fresh?{...u}:u;A.af318SkinBegin([drawKey]);a(A.skin2D(ctx,K,M,V,1,null,null,drawKey,[st.P.cx,st.P.cy]));
    const variant=version+(fresh?'-fresh':'-cached'),filename=[variant,id,width,facing,i].join('_')+'.rgba';fs.writeFileSync(path.join(root,filename),paint.rgba);const {rgba,...meta}=paint;report.push({variant,id,screenWidth:width,facing,i,t,phase,filename,sha256:sha(rgba),...meta});
   }
  }
 }
}
const by=new Map(report.map(v=>[[v.variant,v.id,v.screenWidth,v.facing,v.i].join('|'),v]));const same=(a,b)=>['width','height','x0','y0','x','y','sx','sy','sha256'].every(k=>a[k]===b[k]);
const parity={old:[0,0,0,0,0,0],new:[0,0,0,0,0,0]};const byId={};
for(const r of report.filter(v=>v.variant.endsWith('-cached'))){const ver=r.variant.split('-')[0],f=by.get([ver+'-fresh',r.id,r.screenWidth,r.facing,r.i].join('|'));const match=same(r,f);if(match)parity[ver][r.i]++;const key=ver+'|'+r.id;byId[key]??=[0,0,0,0,0,0];if(match)byId[key][r.i]++;}
a.equal(report.length,192);for(const i of [0,1,3,4,5])a.equal(parity.new[i],8,'current phase edge raster mismatch '+i);a.equal(parity.old[0],8);
const freshParity=report.filter(v=>v.variant==='old-fresh').filter(v=>same(v,by.get(['new-fresh',v.id,v.screenWidth,v.facing,v.i].join('|')))).length;a.equal(freshParity,48,'base pose or atlas unexpectedly changed');
const result={samples:report.length,parity,byId,freshParity,scope:'actual extracted AF321 rig pose, CPU mesh and original atlas raster, mock Canvas host and forced fresh bake; no full match or FPS'};fs.writeFileSync(path.join(root,'raster.json'),JSON.stringify({result,report},null,2),{flag:'wx'});console.log(JSON.stringify(result,null,2));
