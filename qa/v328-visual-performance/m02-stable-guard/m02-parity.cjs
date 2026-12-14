'use strict';
const fs=require('fs'),a=require('assert/strict'),path=require('path');let pixels;
global.window={};global.document={createElement:()=>({getContext:()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)})})})};
const A=require('./before.cjs'),B=require('./after.cjs'),root=process.argv[2],rows=JSON.parse(fs.readFileSync(path.join(root,'roster.json')));let poses=0,rigs=0;
for(const row of rows.filter(r=>r.route==='rig'&&r.id==='af37_agir_zirhli')){
 pixels=fs.readFileSync(path.join(root,row.id+'.rgba'));const K=[A,B].map(M=>{const k={name:row.id,rig:M.RIGS[row.id],img:{complete:true}};M.build(k);return k});a.deepEqual(K[0].mesh.data,K[1].mesh.data);a.deepEqual(K[0].mesh.index,K[1].mesh.index);a.deepEqual(K[0].meta,K[1].meta);rigs++;
 for(const width of [740,800])for(const facing of [-1,1]){
  const st=[A.newState(),B.newState()];st.forEach(s=>s.stunPh=0);let X=width/2,hp=100,hits=0;const pxCss=width===740?45:49,k=pxCss/K[0].Hs,dt=1/60;
  for(let i=0;i<240;i++){
   const t=i*dt,walking=i<90,attack=i>=120&&i<180,special=i>=180&&i<216,hurt=i===216,dead=i>=228;if(walking)X+=facing*80*dt;if(i===150)hits++;if(hurt)hp-=5;
   const u={heroType:row.id,hp,_afHits:hits,_afHitAt:i>=150?150*dt:-9,_af290WindAt:attack?120*dt:0,_af290WindEnd:attack?150*dt:0};const P=special?{s:1+Math.floor((i-180)/12),p:((i-180)%12)/11}:null;
   const env={t,dt,X,facing,vCss:80,pxCss,k,eng:attack,cd:attack?Math.max(0,(150-i)*dt):1,period:1,hits,hitAt:u._afHitAt,flash:hurt?.16:0,hp,stun:i>=218&&i<222,ranged:false,flight:0,dead,deathT:dead?(i-228)*dt:0,cls:K[0].rig.body==='heavy'?'heavy':'soldier',lunge:0,softMinionHurt:true};if(row.id==='af37_orman_okcu'&&attack)env.m03Phase=i<150?-1+(i-120)/30:Math.min(1,(i-150)*dt/.23);
   const [m,n]=[A,B].map((M,j)=>M.pose(K[j],st[j],{...env,bulkGrip:M.bulkPose(u,P,t)}));for(const b of [0,1,2,5,6,7,8,9,10,12,13,14])a.deepEqual(m.slice(b*6,b*6+6),n.slice(b*6,b*6+6),'unchanged bone '+b+' frame '+i);if(walking||dead||env.stun||hurt)a.deepEqual(m,n,'nonattack frame '+i);a([...m].every(Number.isFinite));poses++;
  }
 }
}
a.equal(rigs,1);a.equal(poses,960);console.log(JSON.stringify({rigs,poses,scope:'exact mesh and pose parity for other rigs, mock image host'}));
