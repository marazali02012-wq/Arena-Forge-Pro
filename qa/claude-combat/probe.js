
window.afStall=(()=>{
 const raf=requestAnimationFrame.bind(window),stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 const seedFn=s=>{let x=s>>>0;Math.random=()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296;};};
 return {run:(n,ms,seed)=>new Promise(resolve=>{
   stop();seedFn(seed);window.__AF321_FORCE_2D=!window.__afGL;window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
   stop();
   const meta=window.__AF37Meta||{};let roster=Object.keys(meta).filter(k=>{try{return heroStats(k)}catch(_){return false}});
   if(window.__afRoster)roster=window.__afRoster;
   const NAT=!!window.__afNatural;if(!NAT){units=[];af323Shots=[];af323Resolved=[];af285ResetBattleEffects();}
   let uid=500,plays=0,playRej=0,playClock=0;
   const mk=(i,team,lane,x)=>{const type=roster[(i*7+(team==='enemy'?3:0))%roster.length],s=heroStats(type),dir=team==='ally'?1:-1;
     const u={uid:uid++,team,lane,x,hp:s.hp*(window.__afHpMul||6),maxHp:s.hp*(window.__afHpMul||6),atk:s.atk,power:s.power,speed:dir*s.speed,mass:s.mass,cd:.3+(i%4)*.07,attackPeriod:s.period,phase:i*.11,heroType:type,level:s.level,isRoster:true,isHero:false,facingDir:dir,dots:{}};
     units.push(u);try{af264Start(u)}catch(_){};return u;};
   if(!NAT)for(let i=0;i<n;i++){const team=i%2?'enemy':'ally',lane=Math.floor(i/2)%3,depth=Math.floor(i/6);mk(i,team,lane,team==='ally'?.18+depth*.03:.82-depth*.03);}
   const oldAttack=attack;let attacks=0;
   let atkFalse=0;const falseBy={};attack=function(u,t){const hp0=t&&t.hp;const r=oldAttack.apply(this,arguments);if(r===false){atkFalse++;const k=(u.heroType||u.enemyType)+(af378InLoop?'|loop':'');falseBy[k]=(falseBy[k]||0)+1;}else{u.__lastAtk=elapsed;u.__atkN=(u.__atkN||0)+1;}attacks++;return r};
   const stalls=new Map(),drawT=[],tickT=[];const oldTick=tick,oldDraw=draw;
   const oldDH=drawHero;let jumpBig=0,jumpMax=0,jumpY=0,jumpX=0,jumpBy={};let dOrder=null,inv=0,invFrames=0,pairsChecked=0;drawHero=function(u){if(dOrder&&u)dOrder.push(u);return oldDH.apply(this,arguments)};
   draw=function(...a){const t0=performance.now();dOrder=[];try{return oldDraw.apply(this,a)}finally{drawT.push(performance.now()-t0);const o=dOrder;dOrder=null;let fi=0;
     for(let i=0;i<o.length;i++){const a=o[i],va=a._vis;if(!va||a.hp<=0)continue;for(let j=i+1;j<o.length;j++){const b=o[j],vb=b._vis;if(!vb||b.hp<=0||b.lane!==a.lane)continue;
       const ox=Math.min(va.x+va.px*.3,vb.x+vb.px*.3)-Math.max(va.x-va.px*.3,vb.x-vb.px*.3);if(ox<=Math.min(va.px,vb.px)*.15)continue;pairsChecked++;
       if(va.y>vb.y+2){fi++;}}}
     inv+=fi;if(fi)invFrames++;
     if(!window.__trk){for(const u of o){if(u.hp>0&&u._vis&&u.__lsd!==undefined&&u.__lsd!==u._afMeleeFlankSide&&u.__lsd!==0&&u._afMeleeFlankSide&&(u._afMeleeFlankBlend||0)>.95&&elapsed>3){window.__trk={u,frames:[],cx:u._vis.x,cy:u._vis.y-u._vis.px*.45,px:u._vis.px,t:elapsed,from:u.__lsd,to:u._afMeleeFlankSide};break;}}}
     for(const u of o)u.__lsd=u._afMeleeFlankSide||0;
     if(window.__trk&&window.__trk.frames.length<9){const T=window.__trk,cv=ctx.canvas,sc=cv.width/cv.clientWidth,w=T.px*1.6*sc,c2=document.createElement('canvas');c2.width=Math.round(w);c2.height=Math.round(w);c2.getContext('2d').drawImage(cv,(T.cx*sc-w/2),(T.cy*sc-w/2),w,w,0,0,c2.width,c2.height);T.frames.push(c2.toDataURL('image/png'));}
     for(const u of o){const v=u._vis;if(!v||u.hp<=0){u.__pv=null;continue;}const pv=u.__pv;if(pv){const dy=Math.abs(v.y-pv.y),dx=Math.abs(v.x-pv.x)-Math.abs(laneX(u.x)-laneX(pv.ux));const th=Math.max(3,v.px*.06);if(dy>8)jumpBig++;if(dy>jumpMax)jumpMax=dy;if(dy>th){jumpY++;const k=(u._afMeleeSlotActive?'flank':'')+(u._afCrowdPassActive?'crowd':'')+(u._afTower?'tower':'')+((u._af285S|0)?'skill':'');jumpBy[k]=(jumpBy[k]||0)+1;}if(dx>th)jumpX++;}u.__pv={x:v.x,y:v.y,ux:u.x};}
   }};
   const spikes=[];let lastN=0;tick=function(...a){const t0=performance.now();const n0=units.length;try{return oldTick.apply(this,a)}finally{const dt=performance.now()-t0;tickT.push(dt);if(dt>18&&spikes.length<60)spikes.push([+elapsed.toFixed(2),+dt.toFixed(1),units.length-n0,units.length]);check();}};
   let spawnClock=0,lastEl=0,i2=n;
   const seenShot=new WeakSet();let shotsRes=0,shotsFizz=0;
   const sp={};let flick=0,flickBy={},moveFlick=0;
   const check=()=>{
     if(!playing)return;
     for(const u of units){if(u.hp<=0)continue;let def=null;try{def=af285Def(u)}catch(_){}if(def){const k=u.heroType||u.enemyType;const r=sp[k]||(sp[k]={units:new Set(),casts:0,readyFight:0,fight:0});r.units.add(u.uid);if(u._afEng===1)r.fight+=1/60;const S=u._af285S|0;if(S&&!u.__spWas)r.casts++;u.__spWas=!!S;if(!S&&u._afEng===1&&elapsed>=(u._af285R||0)){let free=false;try{free=af285Free(u)}catch(_){}if(free)r.readyFight+=1/60;}}
       const st=(u._afEng?1:0)+(u.animMove>1e-6?2:0);const h=u.__sth||(u.__sth=[]);if(h.length&&h[h.length-1]!==st)window.__trans=(window.__trans||0)+1;h.push(st);if(h.length>6)h.shift();
       if(h.length>=4){const a=h[h.length-4],b=h[h.length-3],c=h[h.length-2],d=h[h.length-1];
         if(((a&1)===(d&1))&&((b&1)!==(a&1)||(c&1)!==(a&1))&&!(((b&1)!==(a&1))&&((c&1)!==(a&1))&&false)){if((b&1)!==(a&1)&&(c&1)===(a&1)){flick++;const k=u.heroType||u.enemyType;flickBy[k]=(flickBy[k]||0)+1;}}
         if((a&2)===(c&2)&&(b&2)!==(a&2))moveFlick++;}}for(const sh of af323Resolved){if(seenShot.has(sh))continue;seenShot.add(sh);if(sh.kind==='shell'||sh.tower)continue;shotsRes++;if(sh.fizzled)shotsFizz++;}
     // keep a crowd flowing
     if(NAT&&elapsed-playClock>.5){playClock=elapsed;const ids=battleHandSlots.filter(id=>battleCardMap[id]&&af334CardCost(battleCardMap[id].type,'ally')<=gold);if(ids.length){const cnt=[0,1,2].map(l=>units.filter(e=>e.team==='enemy'&&e.hp>0&&e.lane===l).length-units.filter(e=>e.team==='ally'&&e.hp>0&&e.lane===l).length*.5);const lane=cnt.indexOf(Math.max(...cnt));const r=af330Command({type:'playCard',side:'ally',cardId:ids[Math.floor(Math.random()*ids.length)],lane,x:.16});if(r&&r.ok===false)playRej++;else plays++;}}
     if(!NAT&&elapsed-spawnClock>1.6&&units.filter(u=>u.hp>0).length<n+6){spawnClock=elapsed;for(let k=0;k<2;k++){const team=k?'enemy':'ally';mk(i2++,team,i2%3,team==='ally'?.12:.88);}}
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
   const base=performance.now();last=base;lastPresentedFrame=base;let ts=base;const steps=Math.round(ms/1000*60);const mem=[];const loop=(k)=>{if(k%1800===0){try{gc();}catch(_){}mem.push([+elapsed.toFixed(0),Math.round(performance.memory.usedJSHeapSize/1048576*10)/10,units.length,(typeof particles!=='undefined'?particles.length:0),(typeof AF222_PROCS!=='undefined'?AF222_PROCS.length:0),af323Resolved.length,af323Shots.length]);}for(let j=0;j<120&&k<steps;j++,k++){ts+=1000/60;tick(ts);stop();}if(k<steps&&playing)setTimeout(()=>loop(k),0);else end();};
   const end=()=>{stop();tick=oldTick;draw=oldDraw;attack=oldAttack;drawHero=oldDH;
     const st=a=>{const v=a.slice().sort((x,y)=>x-y),at=p=>+(v[Math.min(v.length-1,Math.floor(v.length*p))]||0).toFixed(2);return{n:v.length,p50:at(.5),p95:at(.95),max:at(1)}};
     const list=[...stalls.values()].sort((a,b)=>b.frames-a.frames);
     resolve({summary:{elapsed:+elapsed.toFixed(2),attacks,units:units.length,live:units.filter(u=>u.hp>0).length,stallUnits:list.length,stallFrames:list.reduce((s,x)=>s+x.frames,0),depthInv:inv,gl:(()=>{try{return AF321.hasGL()}catch(e){return 'err:'+e}})(),trk:window.__trk?{t:window.__trk.t,from:window.__trk.from,to:window.__trk.to,type:window.__trk.u.heroType,frames:window.__trk.frames}:null,jumpBig,jumpMax:+jumpMax.toFixed(1),jumpY,jumpX,jumpBy,plays,playRej,result:{playing,enemyHP:typeof enemyHP!=='undefined'?[...enemyHP]:null,allyTowerHP:typeof allyTowerHP!=='undefined'?[...allyTowerHP]:null},special:Object.entries(sp).map(([k,r])=>[k,r.units.size,r.casts,+r.fight.toFixed(1),+r.readyFight.toFixed(1)]).sort((a,b)=>b[4]-a[4]),trans:window.__trans||0,flick,moveFlick,flickBy:Object.entries(flickBy).sort((a,b)=>b[1]-a[1]).slice(0,8),mem,spikes,shotsRes,shotsFizz,atkFalse,falseBy:Object.entries(falseBy).sort((a,b)=>b[1]-a[1]).slice(0,8),depthInvFrames:invFrames,pairs:pairsChecked,tick:st(tickT),draw:st(drawT),errors:window.__arenaForgeTickErrors||0,drawErrors:window.__afDrawErrors||0},stalls:list.slice(0,40)});};
   loop(0);
 })};
})();
