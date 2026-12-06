'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,variant='stock']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
const probe=`
window.m28QA=(()=>{
 const id='af37_lav_golemi';let g,draws=[],poses=[],lastBad=0;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const hit=af285Dmg;af285Dmg=function(u,t,n,...a){const before=t.hp,b=t.absorb||0;const r=hit.call(this,u,t,n,...a);if(g&&u===g.a)g.hits.push([t.uid,n,before,t.hp,b,t.absorb||0,elapsed]);return r;};
 const burn=af285Burn;af285Burn=function(u,t,n,d){const r=burn.call(this,u,t,n,d);if(g&&u===g.a)g.burn.push([t.uid,n,d,Object.keys(t.dots||{}),elapsed]);return r;};
 const normal=af323ApplyHit;af323ApplyHit=function(u,t,n,...a){const b=t.hp;const r=normal.call(this,u,t,n,...a);if(g&&u===g.a&&t.hp<b)g.norm.push([n,b,t.hp,elapsed]);return r;};
 if(typeof afM28Ground==='function'){const d=afM28Ground;afM28Ground=function(...a){const r=d(...a);if(r?.length)draws.push(...r);return r;};}
 if(typeof afM28Pose==='function'){const d=afM28Pose;afM28Pose=(...a)=>{const r=d(...a);if(r)poses.push([r.k,r.q]);return r;};}
 const unit=(heroType,team,lane,x,uid)=>{const s=heroStats(heroType),hp=uid===1?s.hp:1500;return {uid,heroType,team,lane,x,hp,maxHp:hp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};};
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,kind){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=eventClock=0;af330State=0x310025;let seed=0x310025;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const d=team==='ally'?1:-1,red=d===1?'enemy':'ally',x=d===1?.36:.64;
  const a=unit(id,team,lane,x,1),enemy=unit('af37_kilicli_asker',red,lane,x+d*.052,2),alt=unit('af37_kilicli_asker',red,lane,x+d*.103,3);
  const squad=[[-.029,10,-1],[-.061,11,-1],[-.094,12,-1],[-.123,13,-1],[.138,14,-1],[-.023,15,1],[-.166,16,-1]].map(([p,i,l])=>unit('af37_kilicli_asker',team,l<0?lane:(lane+1)%3,x+d*p,i));
  alt.x=x+d*.119;const more=[[.033,4],[.015,6],[.082,5],[.065,8]].map(([r,n])=>unit('af37_kilicli_asker',red,lane,x+d*r,n));
  units=[a,enemy,alt,...more,unit('af37_kilicli_asker',red,(lane+1)%3,x+d*.029,7)];
  if(kind==='normal'){a._af285R=Infinity;a.cd=.09;}
  if(kind==='ward'){alt.isBoss=true;enemy.absorb=80;enemy.absorbUntil=25;}
  if(kind==='immune')enemy.immuneUntil=25;
  if(kind==='absent'){for(const v of units.slice(1))v.x=x+d*.22;}
  if(kind==='barrier')enemy.isBarrier=true;
  if(kind==='cap')for(let i=0;i<8;i++)AF285_POOLS.push({source:a,lane:(lane+1)%3,x:.9,atk:0,next:99,end:99});
  if(kind==='cross')enemy.lane=(lane+1)%3;
  af285Lite=()=>kind==='lite';
  g={a,enemy,alt,kind,d,x,hits:[],burn:[],norm:[],moved:false};lastBad=window.__arenaForgeTickErrors||0;last=lastPresentedFrame=performance.now();draw(.016);return [a.atk,x,a._af321?.K?.name,a._af321?.K?.rig?.f??null];
 },
 step(save){stop();enemyClock=eventClock=0;draws=[];poses=[];const {a,enemy,kind,d,x}=g;
  if(!g.moved&&(a._af285S|0)===2&&kind==='move'){for(const v of units)if(v!==a)v.x=x+d*.27;g.moved=true;}
  if(!g.moved&&kind==='exit'&&g.hits.length>=5){for(const v of units)if(v!==a)v.x=x+d*.29;g.moved=true;}
  if(!g.moved&&kind==='enter'&&g.hits.length>=5){g.alt.x=g.x+d*.019;g.moved=true;}
  if((a._af285S|0)===1&&kind==='stun')a.stunUntil=elapsed+1.7;
  tick(last+40);stop();
  const state={t:elapsed,phase:a._af285S||0,units:units.map(u=>[u.uid,u.x,u.hp,u.absorb||0,u.stunUntil||0,u.isBoss||0,Object.entries(u.dots||{}).map(([k,v])=>[k,v.dps,v.until,v.team,v.key,v.acc,v.tick])]),hits:g.hits.slice(),burn:g.burn.slice(),norm:g.norm.slice(),sheets:af285Fx.filter(f=>f.card===id&&f.k==='sheetfx').map(f=>[f.x0,f.t0,f.life]),fx:af285Fx.filter(f=>f.card===id&&f.k==='lava_pool').map(f=>[f.id,f.x0,f.t0,f.life]),pool:AF285_POOLS.map(o=>[o.x,o.lane,o.next,o.end]),draws:draws.slice(),poses:poses.slice(),errors:(window.__arenaForgeTickErrors||0)-lastBad};
  if(save)state.jpg=(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.93).split(',')[1];
  return state;
 }
 };
})();`;
const html=src.replace(marker,probe+marker);
(async()=>{fs.mkdirSync(out,{recursive:true});const srv=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});await new Promise(r=>srv.listen(0,'127.0.0.1',r));let b;
 try{b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});const p=await b.newPage({viewport:{width:740,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'domcontentloaded',timeout:180000});await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.m28QA,{},{timeout:90000});const guest=p.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});assert.equal(await p.evaluate(()=>m28QA.start()),true);
 const sel=[[740,0,'ally'],[740,1,'enemy'],[740,2,'ally'],[800,1,'enemy']], specs=[...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),...['normal','lite','move','absent','stun','ward','immune','barrier','cap','exit','enter'].flatMap(k=>sel.slice(0,k==='normal'||k==='lite'?4:2).map(z=>[...z,k]))];
 const res=[];for(const [w,l,t,k] of specs.filter(([w,l,t,k])=>['full', 'lite', 'move', 'cap', 'enter', 'exit', 'immune'].includes(k)&&(k==='full'?((w===740&&l===0&&t==='ally')||(w===800&&t==='enemy')||(w===740&&l===2&&t==='ally')):(l!==2&&w===740)))){await p.setViewportSize({width:w,height:360});await p.waitForFunction(()=>m28QA.ready(),{},{timeout:90000});const init=await p.evaluate(([t,l,k])=>m28QA.set(t,l,k),[t,l,k]);
 const label=[w,l,t,k].join('-'),movie=k==='full'&&((w===740&&l===0&&t==='ally')||(w===800&&t==='enemy')),trace=[];
 if(movie)fs.mkdirSync(path.join(out,label),{recursive:true});
 for(let i=0;i<(k==='normal'||k==='stun'||k==='absent'||k==='cap'||k==='move'?54:108);i+=6){
  const rows=await p.evaluate(([i,m,n])=>Array.from({length:n},(_,j)=>m28QA.step(m&&i+j<88)),[i,movie,6]);for(const z of rows){if(z.jpg){fs.writeFileSync(path.join(out,label,String(trace.length).padStart(4,'0')+'.jpg'),Buffer.from(z.jpg,'base64'));delete z.jpg;} trace.push(z);}
 }
 assert.deepEqual(err,[]);assert.ok(trace.every(z=>z.errors===0));res.push({label,init,trace});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res));const tail=trace.at(-1),at=trace.find(z=>z.fx.length);console.log(label,JSON.stringify({hits:tail.hits.length,unique:[...new Set(tail.hits.map(h=>h[0]))],ticks:[...new Set(tail.hits.map(h=>Number(h[6].toFixed(2))))],normal:tail.norm.length,fx:at?.fx,sheets:[...new Set(trace.flatMap(j=>j.sheets.map(f=>f[0])))],ground:trace.filter(j=>j.draws.length).length}));}
 }finally{await b?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

