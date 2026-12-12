
window.afStall=(()=>{
 const raf=requestAnimationFrame.bind(window),stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 const seedFn=s=>{let x=s>>>0;Math.random=()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296;};};
 return {run:(n,ms,seed)=>new Promise(resolve=>{
   stop();seedFn(seed);window.__AF321_FORCE_2D=true;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();
   const meta=window.__AF37Meta||{};let roster=Object.keys(meta).filter(k=>{try{return heroStats(k)}catch(_){return false}});
   if(window.__afRoster)roster=window.__afRoster;
   units=[];af323Shots=[];af323Resolved=[];af285ResetBattleEffects();
   let uid=500;
   const mk=(i,team,lane,x)=>{const type=roster[(i*7+(team==='enemy'?3:0))%roster.length],s=heroStats(type),dir=team==='ally'?1:-1;
     const u={uid:uid++,team,lane,x,hp:s.hp*(window.__afHpMul||6),maxHp:s.hp*(window.__afHpMul||6),atk:s.atk,power:s.power,speed:dir*s.speed,mass:s.mass,cd:.3+(i%4)*.07,attackPeriod:s.period,phase:i*.11,heroType:type,level:s.level,isRoster:true,isHero:false,facingDir:dir,dots:{},_af285R:Infinity};
     units.push(u);try{af264Start(u)}catch(_){};return u;};
   for(let i=0;i<n;i++){const team=i%2?'enemy':'ally',lane=Math.floor(i/2)%3,depth=Math.floor(i/6);mk(i,team,lane,team==='ally'?.18+depth*.03:.82-depth*.03);}
   const oldAttack=attack;let attacks=0;
   attack=function(u,t){u.__lastAtk=elapsed;u.__atkN=(u.__atkN||0)+1;attacks++;return oldAttack.apply(this,arguments)};
   const stalls=new Map(),drawT=[],tickT=[];const oldTick=tick,oldDraw=draw;
   const oldDH=drawHero;let dOrder=null,inv=0,invFrames=0,pairsChecked=0;drawHero=function(u){if(dOrder&&u)dOrder.push(u);return oldDH.apply(this,arguments)};
   draw=function(...a){const t0=performance.now();dOrder=[];try{return oldDraw.apply(this,a)}finally{drawT.push(performance.now()-t0);const o=dOrder;dOrder=null;let fi=0;
     for(let i=0;i<o.length;i++){const a=o[i],va=a._vis;if(!va||a.hp<=0)continue;for(let j=i+1;j<o.length;j++){const b=o[j],vb=b._vis;if(!vb||b.hp<=0||b.lane!==a.lane)continue;
       const ox=Math.min(va.x+va.px*.3,vb.x+vb.px*.3)-Math.max(va.x-va.px*.3,vb.x-vb.px*.3);if(ox<=Math.min(va.px,vb.px)*.15)continue;pairsChecked++;
       if(va.y>vb.y+2){fi++;}}}
     inv+=fi;if(fi)invFrames++;}};
   tick=function(...a){const t0=performance.now();try{return oldTick.apply(this,a)}finally{tickT.push(performance.now()-t0);check();}};
   let spawnClock=0,lastEl=0,i2=n;
   const check=()=>{
     if(!playing)return;
     // keep a crowd flowing
     if(elapsed-spawnClock>1.6&&units.filter(u=>u.hp>0).length<n+6){spawnClock=elapsed;for(let k=0;k<2;k++){const team=k?'enemy':'ally';mk(i2++,team,i2%3,team==='ally'?.12:.88);}}
     for(const u of units){
       if(u.hp<=0||u.isBarrier||(u.stunUntil||0)>elapsed)continue;
       const r=unitAttackRange(u);let best=null,bd=1;
       for(const e of units){if(e.team===u.team||e.hp<=0||e.lane!==u.lane||e.isBarrier)continue;try{if(af264Hidden(e)||af264Buried(e)||afp179IsBuried(e))continue}catch(_){}
         const fwd=u.team==='ally'?e.x>=u.x-.002:e.x<=u.x+.002;const d=Math.abs(e.x-u.x);if(fwd&&d<bd){bd=d;best=e;}}
       const inReach=best&&bd<=r;
       const per=af327Period(u);
       const since=elapsed-(u.__lastAtk??u.__inReachSince??elapsed);
       if(inReach){if(u.__inReachSince==null)u.__inReachSince=elapsed;}else u.__inReachSince=null;
       if(inReach&&elapsed-u.__inReachSince>per*2+.6&&(u.__lastAtk==null||elapsed-u.__lastAtk>per*2+.6)){
         const k=u.uid;const s=stalls.get(k)||{uid:k,type:u.heroType,team:u.team,lane:u.lane,first:+elapsed.toFixed(2),frames:0,samples:[]};
         s.frames++;s.last=+elapsed.toFixed(2);
         if(s.samples.length<4&&s.frames%20===1)s.samples.push({t:+elapsed.toFixed(2),x:+u.x.toFixed(4),tx:+best.x.toFixed(4),tType:best.heroType,d:+bd.toFixed(4),range:r,cd:+u.cd.toFixed(3),eng:u._afEng,tgt:u._afTgt?u._afTgt.uid:null,bestUid:best.uid,slot:u._afMeleeSlotActive,crowd:+(u._afCrowdWait||0).toFixed(2),lock:u._afPortalLock||0,busy:(()=>{try{return af285Busy(u)}catch(_){return'?'}})(),support:(u._af279SupportUntil||0)>elapsed,wind:u._af290WindEnd||0,atkN:u.__atkN||0,pack:u._afSkeletonPack||0});
         stalls.set(k,s);
       }
     }
   };
   const base=performance.now();last=base;lastPresentedFrame=base;let ts=base;const steps=Math.round(ms/1000*60);const loop=(k)=>{for(let j=0;j<120&&k<steps;j++,k++){ts+=1000/60;tick(ts);stop();}if(k<steps&&playing)setTimeout(()=>loop(k),0);else end();};
   const end=()=>{stop();tick=oldTick;draw=oldDraw;attack=oldAttack;drawHero=oldDH;
     const st=a=>{const v=a.slice().sort((x,y)=>x-y),at=p=>+(v[Math.min(v.length-1,Math.floor(v.length*p))]||0).toFixed(2);return{n:v.length,p50:at(.5),p95:at(.95),max:at(1)}};
     const list=[...stalls.values()].sort((a,b)=>b.frames-a.frames);
     resolve({summary:{elapsed:+elapsed.toFixed(2),attacks,units:units.length,live:units.filter(u=>u.hp>0).length,stallUnits:list.length,stallFrames:list.reduce((s,x)=>s+x.frames,0),depthInv:inv,depthInvFrames:invFrames,pairs:pairsChecked,tick:st(tickT),draw:st(drawT),errors:window.__arenaForgeTickErrors||0,drawErrors:window.__afDrawErrors||0},stalls:list.slice(0,40)});};
   loop(0);
 })};
})();
