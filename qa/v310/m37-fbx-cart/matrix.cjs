'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,variant='stock']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
const probe=`
window.m37QA=(()=>{
 const id='afn_el_arabali_topcu';let g,draws=[],poses=[],lastBad=0;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const hit=af327DealDamage;af327DealDamage=function(t,n,opt,...a){const b=t.hp,S=t.absorb||0,x=af267Armored(t),r=hit.call(this,t,n,opt,...a);if(g&&opt?.source===g.a&&opt.kind==='af285Physical')g.hits.push([t.uid,n,b,t.hp,S,t.absorb||0,elapsed,x,af264Pierce(g.a,opt.kind)]);return r;};
 const burn=af285Burn;af285Burn=function(u,t,n,d){const r=burn.call(this,u,t,n,d);if(g&&u===g.a)g.burn.push([t.uid,n,d,Object.keys(t.dots||{}),elapsed]);return r;};
 const normal=af323ApplyHit;af323ApplyHit=function(u,t,n,...a){const b=t.hp;const r=normal.call(this,u,t,n,...a);if(g&&u===g.a&&t.hp<b)g.norm.push([n,b,t.hp,elapsed]);return r;};
 if(typeof afM37Draw==='function'){const d=afM37Draw;afM37Draw=function(...a){const r=d(...a);if(r)draws.push([a[0].k,a[0].a,a[0].x0]);return r;};}
 if(typeof window.__afM37Pose==='function'){
  const pose=window.__afM37Pose;window.__afM37Pose=(u,t)=>{const q=pose(u,t);if(q!==null&&g&&u===g.a)poses.push(q);return q;};
 }
 const unit=(heroType,team,lane,x,uid)=>{const s=heroStats(heroType),hp=uid===1?s.hp:uid===2?250:180;return {uid,heroType,team,lane,x,hp,maxHp:hp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};};
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,kind,far){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=eventClock=0;af330State=0x310025;let seed=0x310025;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const d=team==='ally'?1:-1,red=d===1?'enemy':'ally',x=d===1?.36:.64;
  const a=unit(id,team,lane,x,1),enemy=unit(kind==='light'?'af37_kilicli_asker':'af37_agir_zirhli',red,lane,x+d*.12,2),alt=unit('af37_kilicli_asker',red,lane,x+d*.195,3);
  const squad=[[-.029,10,-1],[-.061,11,-1],[-.094,12,-1],[-.123,13,-1],[.138,14,-1],[-.023,15,1],[-.166,16,-1]].map(([p,i,l])=>unit('af37_kilicli_asker',team,l<0?lane:(lane+1)%3,x+d*p,i));
  const more=[[.29,4],[.074,6],[.196,5]].map(([r,n])=>unit('af37_kilicli_asker',red,lane,x+d*r,n));
  units=[a,enemy,alt,...more,unit('af37_kilicli_asker',red,(lane+1)%3,x+d*.029,7)];
  if(far)for(const v of [enemy,alt,...more])v.x+=d*.098;
  if(kind==='normal'){a._af285R=Infinity;a.cd=.09;}
  if(kind==='edge'||kind==='cap'){
   alt.x=x+d*.146;more[0].x=x+d*.177;more[2].x=x+d*.156;
   if(kind==='cap')units.push(unit('af37_kilicli_asker',red,lane,x+d*.131,8),unit('af37_kilicli_asker',red,lane,x+d*.164,9));
  }
  const target=enemy,helper=unit('af37_orman_okcu',team,lane,x-d*.065,9);
  
  if(kind==='immune')for(const v of [...more,...[enemy,alt]])v.immuneUntil=25;
  if(kind==='ward'){target.absorb=80;target.absorbUntil=25;}
  if(kind==='barrier')target.isBarrier=true;

  if(kind==='lethal')target.hp=1;

  if(kind==='far')for(const v of units.slice(1))v.x=x+d*.35;
  if(kind==='NEVER'){enemy.isBoss=true;enemy.absorb=80;enemy.absorbUntil=25;}
  if(kind==='gate')enemy._af264RootGate=25;
  if(kind==='death'){a._af285R=Infinity;a.hp=1;enemy.x=x+d*.035;enemy.cd=.15;enemy.atk=240;}

  if(kind==='absent'){for(const v of units.slice(1))v.x=x+d*.42;}

  af285Lite=()=>kind==='lite';
  g={a,enemy,alt,kind,d,x,hits:[],burn:[],norm:[],moved:false,follow:[],target,helper};lastBad=window.__arenaForgeTickErrors||0;last=lastPresentedFrame=performance.now();draw(.016);return [a.atk,x,a._af321?.K?.name,a._af321?.K?.rig?.f??null];
 },
 step(save,fast){stop();enemyClock=eventClock=0;draws=[];poses=[];const {a,enemy,kind,d,x}=g;
  if(!g.moved&&(a._af285S|0)===2&&kind==='move'){for(const v of units)if(v!==a)v.x=x+d*.42;g.moved=true;}
  if((a._af285S|0)===1&&kind==='stun')a.stunUntil=elapsed+1.7;
  const render=draw;if(fast)draw=function(){};
  try{tick(last+40);}finally{draw=render;}
  stop();
  const state={t:elapsed,phase:a._af285S||0,units:units.map(u=>[u.uid,u.x,u.hp,u.absorb||0,af267Armored(u),Object.entries(u.dots||{}).map(([k,v])=>[k,v.dps,v.until,v.team,v.key,v.acc,v.tick])]),hits:g.hits.slice(),follow:g.follow.slice(),burn:g.burn.slice(),norm:g.norm.slice(),fx:af285Fx.filter(f=>f.card===id&&(f.k==='ability_bolt'||f.k==='ability_burst')).map(f=>[f.id,f.k,f.x0,f.x1??null,f.t0,f.life,f.a]),draws:draws.slice(),poses:poses.slice(),fk:poses.at(-1)??null,sheet:af285Fx.filter(f=>f.card===id&&f.k==='sheetfx'&&f.a===10).map(f=>[f.id,f.lane,f.x0,f.x1,f.t0,f.life]),errors:(window.__arenaForgeTickErrors||0)-lastBad};
  if(save)state.jpg=(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.93).split(',')[1];
  return state;
 }
 };
})();`;
const html=src.replace(marker,probe+marker);
(async()=>{fs.mkdirSync(out,{recursive:true});const srv=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});await new Promise(r=>srv.listen(0,'127.0.0.1',r));let b;
 try{b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});const p=await b.newPage({viewport:{width:740,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'domcontentloaded',timeout:180000});await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.m37QA,{},{timeout:90000});const guest=p.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});assert.equal(await p.evaluate(()=>m37QA.start()),true);
 const sel=[[740,0,'ally'],[740,1,'enemy'],[740,2,'ally'],[800,1,'enemy']], specs=[...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),...['normal','lite','move','absent','stun','ward','immune','barrier','edge','cap','lethal','death'].flatMap(k=>sel.slice(0,k==='normal'||k==='lite'?4:2).map(z=>[...z,k]))];
 const res=[];for(const [w,l,t,k] of (process.env.SMOKE?specs.slice(0,1):process.env.EDGE?specs.filter(([w,l,t,k])=>['light','immune'].includes(k)):process.env.EXTRA?specs.filter(([w,l,t,k])=>k==='full'&&((w===740&&l===0&&t==='ally')||(w===800&&t==='enemy'))):specs)){await p.setViewportSize({width:w,height:360});await p.waitForFunction(()=>m37QA.ready(),{},{timeout:90000});const init=await p.evaluate(([t,l,k,f])=>m37QA.set(t,l,k,f),[t,l,k,!!process.env.EXTRA]);
 const label=[w,l,t,k].join('-'),movie=!!process.env.EXTRA&&k==='full'&&((w===740&&l===0&&t==='ally')||(w===800&&t==='enemy')),trace=[];
 if(movie)fs.mkdirSync(path.join(out,label),{recursive:true});
 for(let i=0;i<(process.env.EXTRA?102:60);i+=6){
  const rows=await p.evaluate(([i,m,n,fast])=>Array.from({length:n},(_,j)=>m37QA.step(m&&i+j<102,fast)),[i,movie,6,!!process.env.FAST]);for(const z of rows){if(z.jpg){fs.writeFileSync(path.join(out,label,String(trace.length).padStart(4,'0')+'.jpg'),Buffer.from(z.jpg,'base64'));delete z.jpg;} trace.push(z);}
 }
 assert.deepEqual(err,[]);assert.ok(trace.every(z=>z.errors===0));res.push({label,init,trace});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res));const tail=trace.at(-1),at=trace.find(z=>z.fx.length);console.log(label,JSON.stringify({target:tail.hits,normal:tail.norm,burn:tail.burn,fx:at?.fx,root:trace.find(j=>j.units.some(u=>u[4]>j.t))?.units.filter(u=>u[4]>0).map(u=>u.slice(4,6).concat(u[0])),draws:trace.filter(x=>x.draws.length).length}));}
 }finally{await b?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

