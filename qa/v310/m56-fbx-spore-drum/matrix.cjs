'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,variant='stock']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
const probe=`
window.m56QA=(()=>{
 const id='afn_mantar_davulcusu';let g,draws=[],lastBad=0,casting=false;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const timed=af327Timed;af327Timed=function(u,k,e,v,n,b){const old=[u[k]??0,u[e]??0],r=timed.call(this,u,k,e,v,n,b);
  if(g&&casting&&k==='_af267Tempo')g.boosts.push([u.uid,v,n,r,...old,u[k],u[e],elapsed,u.lane]);
  return r;};
 const orig=AF285_DEFS[id].impact;AF285_DEFS[id].impact=function(u,c){if(g&&u===g.a){g.flows.push([u.uid,elapsed,u.lane,c.lane,u.x,c.data.launchX]);casting=true;}try{return orig.call(this,u,c);}finally{casting=false;}};
 const normal=af323ApplyHit;af323ApplyHit=function(u,t,n,...a){const b=t.hp;const r=normal.call(this,u,t,n,...a);if(g&&(u===g.a||g.allies.includes(u))&&t.hp<b)g.norm.push([u.uid,t.uid,n,b,t.hp,elapsed]);return r;};
 if(typeof afM56Draw==='function'){const f=afM56Draw;afM56Draw=()=>{const r=f();draws.push(...r);return r;};}
 const unit=(heroType,team,lane,x,uid)=>{const s=heroStats(heroType),hp=uid===1?s.hp:1500;return {uid,heroType,team,lane,x,hp,maxHp:hp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};};
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,kind){
  stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=eventClock=0;af330State=0x310025;let seed=0x310025;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const d=team==='ally'?1:-1,red=d===1?'enemy':'ally',x=d===1?.36:.64;
  const a=unit(id,team,lane,x,1),enemy=unit('af37_kilicli_asker',red,lane,x+d*.215,2);
  const squad=[[-.123,10],[-.064,11],[.065,12],[.129,13],[-.144,14],[.151,15]].map(([p,i])=>unit('af37_kilicli_asker',team,lane,x+d*p,i));
  const off=unit('af37_kilicli_asker',team,(lane+1)%3,x+d*.04,7);
  const away=unit('af37_kilicli_asker',team,lane,x-d*.228,18);
  const farEnemy=unit('af37_kilicli_asker',red,(lane+1)%3,x+d*.17,8);
  const pivot=squad[1];units=[a,enemy,...squad,off,away,farEnemy];
  if(kind!=='cap')units=units.filter(u=>u.uid!==14&&u.uid!==15);
  if(kind==='strong'){pivot._af267Tempo=.60;pivot._af267TempoUntil=13.9;}
  if(kind==='equal'){pivot._af267Tempo=.73;pivot._af267TempoUntil=11.1;}
  if(kind==='equalLong'){pivot._af267Tempo=.73;pivot._af267TempoUntil=16;}
  if(kind==='noFoe')enemy.x=x+d*.38;
  if(kind==='noAlly')units=units.filter(u=>!squad.includes(u));
  if(kind==='normal'){af332B.ally.hero=af332B.enemy.hero='terrin';a._af285R=Infinity;a.cd=.09;enemy.x=x+d*.043;}
  if(kind==='death'){a.hp=1;enemy.x=x+d*.025;enemy.atk=150;enemy.cd=.07;a._af285R=Infinity;}
  if(kind==='cadence'){squad[3].cd=1;enemy.x=x+d*.17;}
  af285Lite=()=>kind==='lite';
  g={a,enemy,off,allies:squad,pivot,kind,d,x,lane,flows:[],boosts:[],norm:[],moved:false,later:false};lastBad=window.__arenaForgeTickErrors||0;last=lastPresentedFrame=performance.now();draw(.016);return [a.atk,x,a._af321?.K?.name,a._af321?.K?.rig?.f??null];
 },
 step(save,quick){stop();enemyClock=eventClock=0;draws=[];const {a,enemy,kind,d,x,lane,pivot}=g;
  if((a._af285S|0)===1&&kind==='stun')a.stunUntil=elapsed+1.7;
  if(!g.moved&&(((a._af285S|0)===1&&kind==='originWind')||((a._af285S|0)===2))){
    if(kind==='originWind'||kind==='originCast'){a.x=x-d*.31;a.lane=(a.lane+1)%3;g.moved=true;}
    if(kind==='escape'){for(const u of g.allies)u.lane=(lane+1)%3;g.moved=true;}
    if(kind==='oneEscape'){pivot.lane=(lane+1)%3;g.moved=true;}
  }
  if(kind==='override'&&!g.later&&g.boosts.length&&elapsed>g.boosts[0][8]+.22){pivot._af267Tempo=.60;pivot._af267TempoUntil=15;g.later=true;}
  if(kind==='midMove'&&!g.later&&g.boosts.length){pivot.lane=(lane+1)%3;g.later=true;}
  const old=draw;if(quick)draw=()=>{};
  try{tick(last+40);}finally{draw=old;}
  stop();
  const state={t:elapsed,phase:a._af285S||0,units:units.map(u=>[u.uid,u.x,u.hp,u.lane,u._af267Tempo||0,u._af267TempoUntil||0,af327Period(u),u.cd]),flows:g.flows.slice(),boosts:g.boosts.slice(),norm:g.norm.slice(),fx:af285Fx.filter(f=>f.card===id).map(f=>[f.id,f.k,f.lane,f.x0,f.x1??null,f.t0,f.life,f.a,f.b]),draws:draws.slice(),errors:(window.__arenaForgeTickErrors||0)-lastBad};
  if(save)state.jpg=(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.93).split(',')[1];
  return state;
 }
 };
})();
`;
const html=src.replace(marker,probe+marker);
(async()=>{fs.mkdirSync(out,{recursive:true});const srv=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});await new Promise(r=>srv.listen(0,'127.0.0.1',r));let b;
 try{b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});const p=await b.newPage({viewport:{width:740,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'domcontentloaded',timeout:180000});await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.m56QA,{},{timeout:90000});const guest=p.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});assert.equal(await p.evaluate(()=>m56QA.start()),true);
 const sel=[[740,0,'ally'],[740,1,'enemy'],[740,2,'ally'],[800,1,'enemy']], specs=[...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),...['normal','lite','strong','equal','equalLong','noFoe','noAlly','escape','oneEscape','originWind','originCast','stun','death','cap','cadence','override','midMove'].flatMap(k=>sel.slice(0,k==='normal'||k==='lite'?4:2).map(z=>[...z,k]))];
 const res=[];for(const [w,l,t,k] of (process.env.EDGE?specs.filter(([w,l,t,k])=>l===0&&t==='ally'&&['strong','equalLong','escape','oneEscape','originWind','originCast','override','midMove'].includes(k)):process.env.EXTRA?[[740,0,'ally','full'],[800,1,'enemy','full']]:specs)){await p.setViewportSize({width:w,height:360});await p.waitForFunction(()=>m56QA.ready(),{},{timeout:90000});const init=await p.evaluate(([t,l,k])=>m56QA.set(t,l,k),[t,l,k]);
 const label=[w,l,t,k].join('-'),movie=!!process.env.EXTRA,trace=[];
 if(movie)fs.mkdirSync(path.join(out,label),{recursive:true});
 for(let i=0;i<(process.env.EXTRA?96:process.env.EDGE?96:96);i+=6){
  const rows=await p.evaluate(([i,m,n,q])=>Array.from({length:n},(_,j)=>m56QA.step(m&&i+j<96,q)),[i,movie,6,!!process.env.FAST]);for(const z of rows){if(z.jpg){fs.writeFileSync(path.join(out,label,String(trace.length).padStart(4,'0')+'.jpg'),Buffer.from(z.jpg,'base64'));delete z.jpg;} trace.push(z);}
 }
 assert.deepEqual(err,[]);assert.ok(trace.every(z=>z.errors===0));res.push({label,init,trace});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res));const at=trace.at(-1);console.log(label,JSON.stringify({boosts:at.boosts,flows:at.flows,normal:at.norm,draws:trace.filter(x=>x.draws.length).length}));}
 }finally{await b?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

