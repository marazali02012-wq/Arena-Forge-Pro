'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
let pixels;global.document={createElement:()=>({getContext:()=>({drawImage(){},getImageData:()=>({data:pixels})})})};
const A=require('./rig-exact.js'),rows=JSON.parse(fs.readFileSync(__dirname+'/matrix.json'));
let frames=0,configs=0;const reports=[];
const pct=(a,q)=>a.length?[...a].sort((x,y)=>x-y)[Math.floor((a.length-1)*q)]:null;
for(const row of rows.filter(r=>r.atlas)){
 pixels=fs.readFileSync(path.join(__dirname,row.m+'.rgba'));assert.equal(pixels.length,512*256*4);
 const K={name:row.id,rig:A.RIGS[row.id],img:{}};A.build(K);assert(K.mesh.nv>0&&K.meta.coreH>0);
 const checks=[];for(const width of [740,800])for(const facing of [-1,1]){
  const st=A.newState(),R=K.rig,pxCss=width===740?45:49,k=pxCss/K.Hs,vCss=80,dt=1/60;
  let X=width/2,prev=[null,null],hp=100;const slide=[],ground=[],grip=[],rawGrip=[],tip=[],specialGrip=[];let hits=0;let lastTip=null,lastTau=null;
  for(let i=0;i<240;i++){
   const t=i*dt,walking=i<120,attack=i>=120&&i<180,special=i>=180&&i<216,hurt=i===216,dead=i>=228;
   if(walking)X+=facing*vCss*dt;
   const hit=attack&&i>=150;if(i===150)hits++;if(hurt)hp-=5;
   const u={heroType:row.id,hp,_afHits:hits,_afHitAt:hit?150*dt:-9,_af290WindAt:attack?120*dt:0,_af290WindEnd:attack?150*dt:0};
   const P=special?{s:1+Math.floor((i-180)/12),p:((i-180)%12)/11}:null;
   const env={t,dt,X,facing,vCss,pxCss,k,eng:attack,cd:attack?Math.max(0,(150-i)*dt):1,period:1,hits,hitAt:hit?150*dt:-9,flash:hurt?.16:0,hp,stun:false,ranged:false,flight:0,dead,deathT:dead?(i-228)*dt:0,cls:R.body==='heavy'?'heavy':'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(u,P,t)};
   if(row.m==='M03'&&attack)env.m03Phase=i<150?-1+(i-120)/30:Math.min(1,(i-150)*dt/.23);
   const M=A.pose(K,st,env);assert.equal(M.length,90);assert([...M].every(Number.isFinite),row.m+' nonfinite '+i);frames++;
   const V=A.view(K,X,200,k,facing*R.f);const wside=R.wh==='L'?0:1;
   for(let j=0;j<2;j++){
    const side=j?'R':'L',f=R['f'+side],hand=R['h'+side],q=A.bonePoint(K,M,A.BONES.SH[j],...f,V),a=A.bonePoint(K,M,A.BONES.FA[j],...hand,V),b=A.bonePoint(K,M,A.BONES.WP[j],...hand,V),phase=(st.p+j*.5)%1;
    assert([...q,...a,...b].every(Number.isFinite));
    const support=walking&&i>=30&&phase<st.sf-.03&&phase>.03&&st.wW>.99&&!R.wings;
    if(support&&prev[j]?.support&&phase>prev[j].phase)slide.push(Math.abs(q[0]-prev[j].x));
    if(support)ground.push(Math.abs(q[1]-(200+k*(K.groundY-K.anchor[1]))));
    prev[j]={support,phase,x:q[0]};
    const g=Math.hypot(a[0]-b[0],a[1]-b[1]);
    if(j===wside&&(attack||special)){rawGrip.push(g);if(!st.P.wt[j]){grip.push(g);if(special)specialGrip.push(g);}}
   }
   const p=A.tipPoint(K,M,V);assert(p.every(Number.isFinite));if(attack&&lastTip&&lastTau!==null&&st.tau!==null)tip.push(Math.hypot(p[0]-lastTip[0],p[1]-lastTip[1]));lastTip=p;lastTau=st.tau;
  }
  configs++;checks.push({width,facing,poseFrames:240,plantedSamples:slide.length,plantedStepP95:pct(slide,.95),ankleBaselineP95:pct(ground,.95),holdingAnchorMax:grip.length?Math.max(...grip):null,includingIntentionalThrustMax:rawGrip.length?Math.max(...rawGrip):null,weaponTipStepP95:pct(tip,.95),specialAnchorMax:specialGrip.length?Math.max(...specialGrip):null});
 }
 reports.push({m:row.m,id:row.id,route:row.route,meshVertices:K.mesh.nv,checks});
}
fs.writeFileSync(__dirname+'/rig-results.json',JSON.stringify({frames,configs,reports},null,2));console.log(JSON.stringify({rigs:reports.length,frames,configs,highest:reports.map(r=>({m:r.m,route:r.route,step:Math.max(...r.checks.map(c=>c.plantedStepP95??0)),grip:Math.max(...r.checks.map(c=>c.holdingAnchorMax??0)),tip:Math.max(...r.checks.map(c=>c.weaponTipStepP95??0))})).sort((a,b)=>b.step-a.step).slice(0,10)}));
