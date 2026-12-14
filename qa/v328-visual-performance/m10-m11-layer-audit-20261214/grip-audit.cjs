'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),path=require('node:path');let pixels,clock=0;
Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};
global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=path.resolve(process.argv[2]),ids=['af37_kizil_duellocu','af37_dovus_ustasi'],result=[];
const dist=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]);
for(const n of [10,20,30,50])for(const width of [740,800]){
 const p=path.join(root,'old.cjs');delete require.cache[require.resolve(p)];const A=require(p),models=ids.map(id=>{pixels=fs.readFileSync(path.join(root,id+'.rgba'));const K={name:id,rig:A.RIGS[id],img:{complete:true,naturalWidth:512,naturalHeight:256}};A.build(K);return K;});const tex=ids.map(id=>fs.readFileSync(path.join(root,id+'.rgba')));
 const actors=Array.from({length:n},(_,i)=>{const st=A.newState();st.stunPh=.5+i*.01;return {heroType:ids[i%2],hp:100,lane:i%3,_afHits:0,_af321:st,i,K:models[i%2],facing:i%4<2?1:-1,lastBake:-1,lastTip:null,lastHand:null}});
 const ctx={globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(){}};
 const sums={n,width,frames:90,bakes:0,maxBakes:0,cold:0,byId:ids.map(id=>({id,attack:0,staleOver2:0,liveHandGapOver2:0,anchoredTipOver2:0,oldTipMax:0,handGapMax:0,oldSum:0,anchorSum:0,control:0,controlStale:0,controlHandGap:0,anchorImproves:0,anchorWorsens:0}))};
 for(let f=0;f<90;f++){
  const t=f/30;clock=1000+t*1000;A.af318SkinBegin(actors);const begin=A.diag.cpuSkinBakes||0;
  for(const u of actors){const {K,i,facing}=u;pixels=tex[i%2];const st=u._af321,active=i%3!==0,age=((f+i*3)%30)/30;let P=null,phase=0,eng=active;
   if(active){if(age<.30){phase=1;P={s:1,p:age/.30};}else if(age<.46){phase=2;P={s:2,p:(age-.30)/.16};}else if(age<.70){phase=3;P={s:3,p:(age-.46)/.24};}}
   u._af285S=phase;u._af285A=phase?t-age:0;st.lastT=t;const pxCss=width===740?45:49,k=pxCss/K.Hs,X=width*(.16+.68*(i+1)/(n+1));
   const env={t,dt:f?1/30:0,X,facing,vCss:48,pxCss,k,eng,cd:1,period:1,hits:0,hitAt:-9,flash:0,hp:100,stun:false,ranged:false,flight:0,dead:false,deathT:0,cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(u,P,t)};
   const M=A.pose(K,st,env),V=A.view(K,X,100+u.lane*55,k,facing*K.rig.f),S=[Math.abs(V[0]),0,0,V[3],0,0],tip=A.tipPoint(K,M,S),hand=A.bonePoint(K,M,A.BONES.FA[1],...K.rig.hR,S),grip=A.bonePoint(K,M,A.BONES.WP[1],...K.rig.hR,S),b=A.diag.cpuSkinBakes||0;
   a(dist(hand,grip)<.0001);
   const handled=A.skin2D(ctx,K,M,V,1,null,null,u,[st.P.cx,st.P.cy]);if((A.diag.cpuSkinBakes||0)>b){u.lastBake=f;u.lastTip=tip;u.lastHand=hand;}
   if(!handled){sums.cold++;continue;}a(u.lastTip&&u.lastHand&&u.lastBake>=0);if(f>=20){const old=dist(tip,u.lastTip),gap=dist(hand,u.lastHand),anchored=[tip[0]+u.lastHand[0]-hand[0],tip[1]+u.lastHand[1]-hand[1]],err=dist(tip,anchored),g=sums.byId[i%2];a(Math.abs(gap-err)<1e-9);
    if(phase){g.attack++;g.staleOver2+=+(old>2);g.liveHandGapOver2+=+(gap>2);g.anchoredTipOver2+=+(err>2);g.oldTipMax=Math.max(g.oldTipMax,old);g.handGapMax=Math.max(g.handGapMax,gap);g.oldSum+=old;g.anchorSum+=err;g.anchorImproves+=+(err+1e-9<old);g.anchorWorsens+=+(err>old+1e-9);}else if(!active){g.control++;g.controlStale+=+(old>2);g.controlHandGap+=+(gap>2);}}
  }
  const bakes=(A.diag.cpuSkinBakes||0)-begin;a(bakes<=4);sums.bakes+=bakes;sums.maxBakes=Math.max(sums.maxBakes,bakes);
 }
 result.push(sums);
}
const totals=ids.map(id=>{let o={id};for(const x of result.flatMap(r=>r.byId).filter(x=>x.id===id)){for(const [k,v] of Object.entries(x)){if(k==='id')continue;o[k]=k.endsWith('Max')?Math.max(o[k]||0,v):(o[k]||0)+v;}}return o;});
console.log(JSON.stringify({result,totals,scope:'actual CPU scheduler/pose, mock Canvas, rig point proxy, not separated raster, native FPS or matches'},null,2));
