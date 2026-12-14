'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),path=require('node:path'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');let pixels,clock=0;
Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};
global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=path.resolve(process.argv[2]),ids=['af37_kizil_duellocu','af37_dovus_ustasi'],report=[];
for(const version of ['old','new'])for(const fresh of [true,false]){
 const file=path.join(root,version+'.cjs');delete require.cache[require.resolve(file)];const A=require(file);
 for(const id of ids){pixels=fs.readFileSync(path.join(root,id+'.rgba'));const K={name:id,rig:A.RIGS[id],img:{complete:true,naturalWidth:512,naturalHeight:256}};A.build(K);a(K.mesh.nv>0);
 for(const width of [740,800])for(const facing of [-1,1]){
  const st=A.newState();st.stunPh=.5;const u={heroType:id,hp:100,lane:1,_afHits:0,_af321:st};let paint;
  const ctx={globalAlpha:1,save(){},restore(){},translate(x,y){this.x=x;this.y=y},scale(x,y){this.sx=x;this.sy=y},drawImage(im,x,y){paint={rgba:Buffer.from(im.rgba),width:im.width,height:im.height,x0:x,y0:y,x:this.x,y:this.y,sx:this.sx,sy:this.sy}}};
  const pxCss=width===740?45:49,k=pxCss/K.Hs,period=1;let X=width/2-facing*30;
  const wind=id===ids[0]?.28:.30,cast=id===ids[0]?.16:.12,rec=id===ids[0]?.24:.25;
  for(let i=0;i<111;i++){
   const t=i/30,dt=i?1/30:0;clock=1000+t*1000;let label='idle',P=null,eng=false,dead=false,flash=0,cd=1,phase=0,start=0;
   if(i<21){label='walk';X+=facing*1.6;}else if(i<27)label='settle';else if(i<45){eng=true;cd=Math.max(0,(36-i)/30);if(i<36){label='normal-wind';u._af290WindAt=.9;u._af290WindEnd=1.2;}else{label='normal-hit';u._afHits=1;u._afHitAt=1.2;cd=1-(i-36)/30;}}
   else if(t<1.6+wind+cast+rec&&t>=1.6){eng=true;const age=t-1.6;if(age<wind){phase=1;start=1.6;P={s:1,p:age/wind};label='special-wind';}else if(age<wind+cast){phase=2;start=1.6+wind;P={s:2,p:(age-wind)/cast};label='special-cast';}else{phase=3;start=1.6+wind+cast;P={s:3,p:(age-wind-cast)/rec};label='special-recovery';}}
   else if(i>=75&&i<81){label='hurt';u.hp=75;flash=i===75?.8:Math.max(0,.8-(i-75)*.2);}
   else if(i>=87){label='death-pose';u.hp=0;dead=true;}
   u._af285S=phase;u._af285A=start;st.lastT=t;
   const env={t,dt,X,facing,vCss:48,pxCss,k,eng,cd,period,hits:u._afHits,hitAt:u._afHitAt??-9,flash,hp:u.hp,stun:false,ranged:false,flight:0,dead,deathT:dead?(i-87)/30:0,cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(u,P,t)};
   const M=A.pose(K,st,env),V=A.view(K,X,200,k,facing*K.rig.f);a(Array.from(M).every(Number.isFinite));const drawKey=fresh?{...u}:u;A.af318SkinBegin([drawKey]);paint=null;const beforeBakes=A.diag.cpuSkinBakes||0;a(A.skin2D(ctx,K,M,V,1,null,null,drawKey,[st.P.cx,st.P.cy]));a(paint&&paint.rgba.some((x,j)=>j%4===3&&x>128));
   const hand=K.rig.hR,h=A.bonePoint(K,M,A.BONES.FA[1],...hand,V),grip=A.bonePoint(K,M,A.BONES.WP[1],...hand,V),gap=Math.hypot(h[0]-grip[0],h[1]-grip[1]);const tip=A.tipPoint(K,M,V);a(Number.isFinite(gap)&&tip.every(Number.isFinite));
   const {rgba,...meta}=paint;const variant=version+(fresh?'-fresh':'-cached'),entry={variant,id,screenWidth:width,facing,i,label,gap,tip,bakes:(A.diag.cpuSkinBakes||0)-beforeBakes,...meta,sha:sha(rgba)};
   if(version==='new'&&width===800&&facing===1&&(i%3===0||[36,57,60,64,69,75,87,110].includes(i))){entry.file=[variant,id,i].join('_')+'.rgba';fs.writeFileSync(path.join(root,entry.file),rgba);}
   report.push(entry);
  }
 }
 }
}
const key=r=>[r.variant,r.id,r.screenWidth,r.facing,r.i].join('|'),map=new Map(report.map(r=>[key(r),r]));const same=(a,b)=>['width','height','x0','y0','x','y','sx','sy','sha'].every(k=>a[k]===b[k]);const groups={};let freshSame=0;
for(const r of report){if(r.variant==='old-fresh'){if(same(r,map.get(key({...r,variant:'new-fresh'}))))freshSame++;}if(r.variant.endsWith('-cached')){const k=r.variant+'|'+r.id+'|'+r.label,g=groups[k]??={frames:0,equal:0,maxGap:0};g.frames++;g.equal+=+same(r,map.get(key({...r,variant:r.variant.replace('cached','fresh')})));g.maxGap=Math.max(g.maxGap,r.gap);g.bakes=(g.bakes||0)+r.bakes;}}
const result={frames:report.length,freshSame,freshTotal:report.filter(r=>r.variant==='old-fresh').length,groups,scope:'controlled 30Hz actual CPU pose+mesh raster; mock Canvas host, no match or drawFallen acceptance'};fs.writeFileSync(path.join(root,'sequence.json'),JSON.stringify({result,report},null,2),{flag:'wx'});console.log(JSON.stringify(result,null,2));
