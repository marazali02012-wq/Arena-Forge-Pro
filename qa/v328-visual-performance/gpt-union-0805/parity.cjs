'use strict';
const fs=require('fs'),path=require('path'),a=require('assert/strict');
const root=path.resolve(process.argv[2]),dir=__dirname;let pixels,clock=0;
Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};
global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const combined=require('./combined.cjs');const baseline=require(path.resolve(process.argv[3]));const refs={af37_agir_zirhli:require(path.resolve(process.argv[4])),af37_samuray:require(path.resolve(process.argv[5])),af37_dovus_ustasi_ii:require(path.resolve(process.argv[6]))};
const rows=JSON.parse(fs.readFileSync(path.join(root,'roster.json')));let poses=0,rigs=0,changed=0,rasterPairs=0;
function raster(A,K,M,V,u,st){let out;const ctx={globalAlpha:1,save(){},restore(){},translate(x,y){this.x=x;this.y=y},scale(x,y){this.sx=x;this.sy=y},drawImage(im,x,y){a(im.rgba);out={w:im.width,h:im.height,x,y,tx:this.x,ty:this.y,sx:this.sx,sy:this.sy,rgba:Buffer.from(im.rgba)}}};const key={...u};A.af318SkinBegin([key]);a(A.skin2D(ctx,K,M,V,1,null,null,key,[st.P.cx,st.P.cy]));return out;}
for(const row of rows.filter(r=>r.route==='rig')){
 const id=row.id,ref=refs[id]||baseline;pixels=fs.readFileSync(id==='af37_dovus_ustasi_ii'?path.join(dir,'m12.rgba'):path.join(root,id+'.rgba'));
 const K=[ref,combined].map(A=>{const k={name:id,rig:A.RIGS[id],img:{complete:true}};A.build(k);return k});a.deepEqual(K[0].mesh.data,K[1].mesh.data);a.deepEqual(K[0].mesh.index,K[1].mesh.index);a.deepEqual(K[0].meta,K[1].meta);a.deepEqual(K[0].items,K[1].items);rigs++;
 for(const width of [740,800])for(const facing of [-1,1]){
  const st=[ref.newState(),combined.newState()];st.forEach(s=>s.stunPh=0);let X=width/2,hp=100,hits=0;const pxCss=width===740?45:49,k=pxCss/K[0].Hs,dt=1/60;
  for(let i=0;i<240;i++){
   const t=i*dt,walking=i<90,attack=i>=120&&i<180,special=i>=180&&i<216,hurt=i===216,dead=i>=228;if(walking)X+=facing*80*dt;if(i===150)hits++;if(hurt)hp-=5;
   const u={heroType:id,hp,_afHits:hits,_afHitAt:i>=150?150*dt:-9,_af290WindAt:attack?120*dt:0,_af290WindEnd:attack?150*dt:0};const P=special?{s:1+Math.floor((i-180)/12),p:((i-180)%12)/11}:null;
   const env={t,dt,X,facing,vCss:80,pxCss,k,eng:attack,cd:attack?Math.max(0,(150-i)*dt):1,period:1,hits,hitAt:u._afHitAt,flash:hurt?.16:0,hp,stun:i>=218&&i<222,ranged:false,flight:0,dead,deathT:dead?(i-228)*dt:0,cls:K[0].rig.body==='heavy'?'heavy':'soldier',lunge:0,softMinionHurt:true};if(id==='af37_orman_okcu'&&attack)env.m03Phase=i<150?-1+(i-120)/30:Math.min(1,(i-150)*dt/.23);
   const [m,n]=[ref,combined].map((A,j)=>A.pose(K[j],st[j],{...env,bulkGrip:A.bulkPose(u,P,t)}));a.deepEqual(m,n,id+' frame '+i);a([...m].every(Number.isFinite));poses++;if(refs[id])changed++;
   if(refs[id]&&[30,108,120,149,150,185,198,209,216,239].includes(i)){clock=1000+t*1000;const V=ref.view(K[0],X,200,k,facing*K[0].rig.f);a.deepEqual(raster(ref,K[0],m,V,u,st[0]),raster(combined,K[1],n,V,u,st[1]),id+' raster '+i);rasterPairs++;}
  }
 }
}
a.equal(rigs,37);a.equal(poses,35520);a.equal(changed,2880);a.equal(rasterPairs,120);console.log(JSON.stringify({rigs,poses,changedRigPoses:changed,otherRigPoses:poses-changed,rasterPairs,scope:'exact source CPU mesh/pose/raster parity with prior local pilots; mock Canvas, no natural battle'}));
