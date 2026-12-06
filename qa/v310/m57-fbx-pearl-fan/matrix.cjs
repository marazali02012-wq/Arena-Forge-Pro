'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,variant='stock']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
const probe=`
window.m57QA=(()=>{
 const id='afn_sedef_pervane';let g,draws=[],lastBad=0;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const hit=af323ApplyHit;af323ApplyHit=function(u,t,d,...rest){const b=t.hp,r=hit.call(this,u,t,d,...rest);if(g&&(t===g.a||u===g.a))g.hits.push([u.uid,t.uid,d,b,t.hp,elapsed]);return r;};
 const defl=af285Deflect;af285Deflect=function(u,t,...rest){const p=t._af285FanReady||0,r=defl.call(this,u,t,...rest);if(g&&t===g.a)g.deflect.push([u.uid,elapsed,r,p,t._af285FanReady||0,t.lane,t.x]);return r;};
 const orig=AF285_DEFS[id].impact;AF285_DEFS[id].impact=function(u,c){const r=orig.call(this,u,c);if(g&&u===g.a)g.cast.push([elapsed,u._af285FanUntil,u.lane,u.x]);return r;};
 if(typeof afM57Draw==='function'){const f=afM57Draw;afM57Draw=()=>{const r=f();draws.push(...r);return r;};}
 const unit=(heroType,team,lane,x,uid)=>{const stats=heroStats(heroType),hp=uid===1?650:1500;return {uid,heroType,team,lane,x,hp,maxHp:hp,atk:stats.atk,speed:0,cd:1e6,attackPeriod:stats.period,mass:stats.mass,power:stats.power,level:stats.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};};
 const nativeShot=(u,t)=>{
  af323Launch(u,t,26,null);const s=af323Shots.at(-1);
  g.launch.push([elapsed,s.t1,u.uid,t.uid,s.lane,s.kind,s.paintFromX,s.paintTargetX]);
 };
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,kind){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=eventClock=0;af330State=0x310025;let seed=0x310025;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const d=team==='ally'?1:-1,red=d===1?'enemy':'ally',x=d===1?.4:.6;
  const a=unit(id,team,lane,x,1),enemy=unit(kind==='magic'?'af37_ates_buyucusu':'af37_orman_okcu',red,lane,x+d*.185,2);
  const squad=[[-.041,10],[-.083,11],[-.138,12]].map(([p,i])=>unit('af37_kilicli_asker',team,lane,x+d*p,i));
  const melee=unit('af37_kilicli_asker',red,lane,x+d*.040,4);
  const off=unit('af37_kilicli_asker',team,(lane+1)%3,x+d*.007,7);
  units=[a,enemy,...squad,off];
  if(kind==='normal'){af332B.ally.hero=af332B.enemy.hero='terrin';a._af285R=Infinity;a.cd=.09;units=[a,melee,...squad,off];}
  if(kind==='death'){a.hp=1;melee.atk=150;melee.cd=.07;a._af285R=Infinity;units=[a,melee,...squad,off];}
  if(kind==='melee')units.push(melee);
  if(kind==='noShooter')units=[a,melee,...squad,off];
  if(kind==='range')enemy.x=x+d*.37;
  if(kind==='gateAtOpen')a._af285FanReady=20;
  af285Lite=()=>kind==='lite';
  g={a,enemy,melee,kind,d,x,lane,cast:[],deflect:[],hits:[],launch:[],seen:new Set(),moved:false,recovered:false};lastBad=window.__arenaForgeTickErrors||0;last=lastPresentedFrame=performance.now();draw(.016);return [a.atk,x,af323IsShooter(enemy)];
 },
 step(save,quick){stop();enemyClock=eventClock=0;draws=[];const {a,enemy,melee,kind,d,x,lane}=g;
  const one=(key,test,fn)=>{if(test&&!g.seen.has(key)){g.seen.add(key);fn();}};
  if(kind==='windStun'&&(a._af285S|0)===1)a.stunUntil=elapsed+3;
  const at=g.cast[0]?.[0];
  one('preattack',kind==='pre'&&elapsed>=10.09,()=>nativeShot(enemy,a));
  if(at!==undefined){
   one('relocate',kind==='move'&&elapsed>=at+.06,()=>{a.x=x-d*.065;a.lane=enemy.lane=(lane+1)%3;});
   one('nearHit',kind==='melee'&&elapsed>=at+.06,()=>af323ApplyHit(melee,a,26));
   one('stunned',kind==='stun'&&elapsed>=at+.06,()=>a.stunUntil=elapsed+1);
   one('first',elapsed>=at+.12,()=>nativeShot(enemy,a));
   one('out',kind==='leave'&&g.seen.has('first')&&elapsed>=g.launch.at(-1)?.[0]+.04,()=>{a.lane=(lane+1)%3;});
   one('back',kind==='leave'&&elapsed>=at+.52,()=>{a.lane=lane;});
   one('second',elapsed>=at+.62,()=>nativeShot(enemy,a));
   one('third',elapsed>=at+2.03,()=>nativeShot(enemy,a));
   one('after',elapsed>=at+3.05,()=>nativeShot(enemy,a));
  }
  const old=draw;if(quick)draw=()=>{};
  try{tick(last+40);}finally{draw=old;}
  stop();
  const state={t:elapsed,phase:a._af285S||0,units:units.map(u=>[u.uid,u.x,u.hp,u.lane,u._af285FanUntil||0,u._af285FanReady||0,u.stunUntil||0]),cast:g.cast.slice(),launch:g.launch.slice(),deflect:g.deflect.slice(),hits:g.hits.slice(),shots:af323Shots.map(s=>[s.u.uid,s.target?.uid,s.kind,s.t0,s.t1,s.lane]),resolved:af323Resolved.map(s=>[s.u.uid,s.target?.uid,s.kind,s.t0,s.t1,s.lane,!!s.fizzled,s.resolvedAt]),fx:af285Fx.filter(f=>f.card===id).map(f=>[f.id,f.k,f.lane,f.x0,f.x1??null,f.t0,f.life,f.a,f.b]),draws:draws.slice(),errors:(window.__arenaForgeTickErrors||0)-lastBad};
  if(save)state.jpg=(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.93).split(',')[1];
  return state;
 }
 };
})();
`;
const html=src.replace(marker,probe+marker);
(async()=>{fs.mkdirSync(out,{recursive:true});const srv=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});await new Promise(r=>srv.listen(0,'127.0.0.1',r));let b;
 try{b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});const p=await b.newPage({viewport:{width:740,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'domcontentloaded',timeout:180000});await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.m57QA,{},{timeout:90000});const guest=p.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});assert.equal(await p.evaluate(()=>m57QA.start()),true);
 const sel=[[740,0,'ally'],[740,1,'enemy'],[740,2,'ally'],[800,1,'enemy']], specs=[...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),...['normal','lite','magic','pre','move','melee','stun','leave','gateAtOpen','noShooter','range','windStun','death'].flatMap(k=>sel.slice(0,k==='normal'||k==='lite'?4:2).map(z=>[...z,k]))];
 const res=[];for(const [w,l,t,k] of (process.env.EDGE?specs.filter(([w,l,t,k])=>l===0&&t==='ally'&&['magic','pre','move','melee','stun','leave','gateAtOpen','windStun'].includes(k)):process.env.EXTRA?[[740,0,'ally','full'],[800,1,'enemy','full']]:specs)){await p.setViewportSize({width:w,height:360});await p.waitForFunction(()=>m57QA.ready(),{},{timeout:90000});const init=await p.evaluate(([t,l,k])=>m57QA.set(t,l,k),[t,l,k]);
 const label=[w,l,t,k].join('-'),movie=!!process.env.EXTRA,trace=[];
 if(movie)fs.mkdirSync(path.join(out,label),{recursive:true});
 for(let i=0;i<120;i+=6){
  const rows=await p.evaluate(([i,m,n,q])=>Array.from({length:n},(_,j)=>m57QA.step(m&&i+j<120,q)),[i,movie,6,!!process.env.FAST]);for(const z of rows){if(z.jpg){fs.writeFileSync(path.join(out,label,String(trace.length).padStart(4,'0')+'.jpg'),Buffer.from(z.jpg,'base64'));delete z.jpg;} trace.push(z);}
 }
 assert.deepEqual(err,[]);assert.ok(trace.every(z=>z.errors===0));res.push({label,init,trace});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res));const at=trace.at(-1);console.log(label,JSON.stringify({cast:at.cast,deflect:at.deflect,hits:at.hits,launch:at.launch.length,draws:trace.filter(z=>z.draws.length).length}));}
 }finally{await b?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

