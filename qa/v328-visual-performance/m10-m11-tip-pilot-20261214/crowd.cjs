'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),path=require('node:path');let pixels,clock=0;
Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};
global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=path.resolve(process.argv[2]),ids=['af37_kizil_duellocu','af37_dovus_ustasi'],result=[];
for(const n of [10,20,30,50])for(const width of [740,800])for(const version of ['old','new']){
 const p=path.join(root,version+'.cjs');delete require.cache[require.resolve(p)];const A=require(p),models=ids.map(id=>{pixels=fs.readFileSync(path.join(root,id+'.rgba'));const K={name:id,rig:A.RIGS[id],img:{complete:true,naturalWidth:512,naturalHeight:256}};A.build(K);return K;});const tex=ids.map(id=>fs.readFileSync(path.join(root,id+'.rgba')));
 const actors=Array.from({length:n},(_,i)=>{const st=A.newState();st.stunPh=.5+i*.01;return {heroType:ids[i%2],hp:100,lane:i%3,_afHits:0,_af321:st,i,K:models[i%2],facing:i%4<2?1:-1,lastBake:-1,lastTip:null,painted:false}});
 const ctx={globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(){}};const sums={version,n,width,frames:90,bakes:0,maxBakes:0,cold:0,attackSamples:0,attackStaleOver2:0,maxAge:0,controlSamples:0,controlStaleOver2:0,controlMaxAge:0,neverBaked:0};
 for(let f=0;f<90;f++){
  const t=f/30;clock=1000+t*1000;A.af318SkinBegin(actors);const begin=A.diag.cpuSkinBakes||0;
  for(const u of actors){const {K,i,facing}=u;pixels=tex[i%2];const st=u._af321,active=i%3!==0,age=((f+i*3)%30)/30;let P=null,phase=0,eng=active;
   if(active){if(age<.30){phase=1;P={s:1,p:age/.30};}else if(age<.46){phase=2;P={s:2,p:(age-.30)/.16};}else if(age<.70){phase=3;P={s:3,p:(age-.46)/.24};}}
   u._af285S=phase;u._af285A=phase?t-age:0;st.lastT=t;const pxCss=width===740?45:49,k=pxCss/K.Hs,X=width*(.16+.68*(i+1)/(n+1));
   const env={t,dt:f?1/30:0,X,facing,vCss:48,pxCss,k,eng,cd:1,period:1,hits:0,hitAt:-9,flash:0,hp:100,stun:false,ranged:false,flight:0,dead:false,deathT:0,cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(u,P,t)};
   const M=A.pose(K,st,env),V=A.view(K,X,100+u.lane*55,k,facing*K.rig.f),tip=A.tipPoint(K,M,[Math.abs(V[0]),0,0,V[3],0,0]),b=A.diag.cpuSkinBakes||0;
   const handled=A.skin2D(ctx,K,M,V,1,null,null,u,[st.P.cx,st.P.cy]);if((A.diag.cpuSkinBakes||0)>b){u.lastBake=f;u.lastTip=tip;}
   if(!handled){sums.cold++;continue;}a(u.lastTip&&u.lastBake>=0);if(f>=20){const stale=Math.hypot(tip[0]-u.lastTip[0],tip[1]-u.lastTip[1])>2;if(phase){sums.attackSamples++;sums.attackStaleOver2+=+stale;sums.maxAge=Math.max(sums.maxAge,f-u.lastBake);}else if(!active){sums.controlSamples++;sums.controlStaleOver2+=+stale;sums.controlMaxAge=Math.max(sums.controlMaxAge,f-u.lastBake);}}
  }
  const bakes=(A.diag.cpuSkinBakes||0)-begin;a(bakes<=4);sums.bakes+=bakes;sums.maxBakes=Math.max(sums.maxBakes,bakes);
 }
 sums.neverBaked=actors.filter(u=>u.lastBake<0).length;result.push(sums);
}
console.log(JSON.stringify({result,scope:'actual CPU pose and bake; 90 synthetic frames, fixed clock, no wall-time or FPS inference'}));
