'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,variant='stock']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
const probe=`
window.m55QA=(()=>{
 const id='afn_kirik_saat_efendisi';let g,draws=[],lastBad=0;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const stun=af285Stun;af285Stun=function(u,t,d){const r=stun.call(this,u,t,d);if(g&&u===g.a)g.stuns.push([t.uid,d,r,t.stunUntil||0,elapsed]);return r;};
 const clock=af285ClockStep;af285ClockStep=function(){const ahead=AF285_CLOCKS.filter(f=>f.source===g?.a&&f.next<=elapsed&&f.until>elapsed);
  const report=ahead.map(f=>[f,af285Foes(f.source,f.lane,f.x,.105).slice(0,6).filter(t=>!t.isBarrier&&(t.immuneUntil||0)<=elapsed).map(t=>t.uid)]);
  const r=clock.call(this);for(const [f,uids] of report)g.pulses.push([elapsed,f.x,f.lane,uids]);return r;};
 const cast=AF285_DEFS[id].onCast;AF285_DEFS[id].onCast=function(u,c){if(g&&u===g.a)g.flows.push([u.uid,elapsed,u.lane,u.x,c.x,this.cast]);return cast.call(this,u,c);};
 const normal=af323ApplyHit;af323ApplyHit=function(u,t,n,...a){const b=t.hp;const r=normal.call(this,u,t,n,...a);if(g&&u===g.a&&t.hp<b)g.norm.push([u.uid,n,b,t.hp,elapsed]);return r;};
 if(typeof afM55Draw==='function'){const f=afM55Draw;afM55Draw=()=>{const r=f();draws.push(...r);return r;};}
 if(typeof afM55Dial==='function'){const f=afM55Dial;afM55Dial=(...args)=>{const r=f(...args);if(r)draws.push(['dial',...r]);return r;};}
 const unit=(heroType,team,lane,x,uid)=>{const s=heroStats(heroType),hp=uid===1?s.hp:1500;return {uid,heroType,team,lane,x,hp,maxHp:hp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};};
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,kind){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=eventClock=0;af330State=0x310025;let seed=0x310025;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const d=team==='ally'?1:-1,red=d===1?'enemy':'ally',x=d===1?.36:.64;
  const a=unit(id,team,lane,x,1),enemy=unit('af37_kilicli_asker',red,lane,x+d*.149,2),alt=unit('af37_kilicli_asker',red,lane,x+d*.222,3);
  const squad=[[-.039,10],[-.074,11],[-.114,12]].map(([p,i])=>unit('af37_kilicli_asker',team,lane,x+d*p,i));
  const off=unit('af37_kilicli_asker',red,(lane+1)%3,x+d*.15,7);
  enemy.atk=67;enemy.attackPeriod=.91;
  units=[a,enemy,alt,...squad,off];
  if(['escape','range','dies','boss','immune','gate','barrier'].includes(kind))units=units.filter(u=>u!==alt);
  if(kind==='normal'){af332B.ally.hero=af332B.enemy.hero='terrin';a._af285R=Infinity;a.cd=.09;enemy.x=x+d*.041;}
  if(kind==='immune')enemy.immuneUntil=25;
  if(kind==='boss')enemy.isBoss=true;
  if(kind==='gate')enemy._af285StunGate=25;
  if(kind==='barrier'){enemy.isBarrier=true;units.push(alt);alt.x=x+d*.133;}
  if(kind==='empty'){enemy.x=x+d*.39;alt.x=x+d*.42;}
  if(kind==='death'){a.hp=1;enemy.x=x+d*.025;enemy.atk=150;enemy.cd=.07;a._af285R=Infinity;}
  if(kind==='cap')for(let i=0;i<8;i++)units.push(unit('af37_kilicli_asker',red,lane,x+d*(.15+.007*(i+1)),40+i));
  if(kind==='capacity')for(let i=0;i<8;i++)AF285_CLOCKS.push({source:{uid:9,team},lane:(lane+2)%3,x:d===1?.94:.06,until:elapsed+3.5,next:elapsed,seen:new WeakSet()});
  af285Lite=()=>kind==='lite';
  g={a,enemy,alt,off,kind,d,x,lane,flows:[],pulses:[],stuns:[],norm:[],moved:false,reentered:false};lastBad=window.__arenaForgeTickErrors||0;last=lastPresentedFrame=performance.now();draw(.016);return [a.atk,x,a._af321?.K?.name,a._af321?.K?.rig?.f??null];
 },
 step(save,quick){stop();enemyClock=eventClock=0;draws=[];const {a,enemy,kind,d,x,lane,off}=g;
  if((a._af285S|0)===1&&kind==='stun')a.stunUntil=elapsed+1.7;
  if(!g.moved&&(a._af285S|0)===2){
    if(kind==='origin'){a.x=x-d*.34;a.lane=(a.lane+1)%3;g.moved=true;}
    if(kind==='escape'){enemy.lane=(a.lane+1)%3;g.moved=true;}
    if(kind==='range'){enemy.x=x+d*.51;g.moved=true;}
    if(kind==='dies'){enemy.hp=0;g.moved=true;}
  }
  if(kind==='enter'&&g.pulses.length>2&&!g.moved){off.lane=lane;off.x=x+d*.197;g.moved=true;}
  if(kind==='reenter'&&g.pulses.length>1&&!g.moved){enemy.lane=(lane+1)%3;g.moved=true;}
  if(kind==='reenter'&&g.pulses.length>5&&!g.reentered){enemy.lane=lane;enemy.x=x+d*.149;g.reentered=true;}
  if(kind==='midDeath'&&g.pulses.length>1&&!g.moved){a.hp=0;g.moved=true;}
  const old=draw;if(quick)draw=()=>{};
  try{tick(last+40);}finally{draw=old;}
  stop();
  const state={t:elapsed,phase:a._af285S||0,units:units.map(u=>[u.uid,u.x,u.hp,u.lane,u.slowUntil||0,u.tslow||0,u.tslowUntil||0,u.stunUntil||0,u._af285StunGate||0,u.isBoss?1:0,u.isBarrier?1:0,u.immuneUntil||0]),flows:g.flows.slice(),pulses:g.pulses.slice(),stuns:g.stuns.slice(),norm:g.norm.slice(),fields:AF285_CLOCKS.map(f=>[f.source.uid,f.lane,f.x,f.until,f.next]),fx:af285Fx.filter(f=>f.card===id).map(f=>[f.id,f.k,f.lane,f.x0,f.x1??null,f.t0,f.life,f.a,f.b]),draws:draws.slice(),errors:(window.__arenaForgeTickErrors||0)-lastBad};
  if(save)state.jpg=(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.93).split(',')[1];
  return state;
 }
 };
})();
`;
const html=src.replace(marker,probe+marker);
(async()=>{fs.mkdirSync(out,{recursive:true});const srv=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});await new Promise(r=>srv.listen(0,'127.0.0.1',r));let b;
 try{b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});const p=await b.newPage({viewport:{width:740,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'domcontentloaded',timeout:180000});await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.m55QA,{},{timeout:90000});const guest=p.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});assert.equal(await p.evaluate(()=>m55QA.start()),true);
 const sel=[[740,0,'ally'],[740,1,'enemy'],[740,2,'ally'],[800,1,'enemy']], specs=[...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),...['normal','lite','boss','immune','gate','barrier','escape','range','dies','origin','empty','stun','death','enter','reenter','midDeath','cap','capacity'].flatMap(k=>sel.slice(0,k==='normal'||k==='lite'?4:2).map(z=>[...z,k]))];
 const res=[];for(const [w,l,t,k] of (process.env.EDGE?specs.filter(([w,l,t,k])=>l===0&&t==='ally'&&['boss','immune','gate','escape','enter','reenter','capacity','cap'].includes(k)):process.env.EXTRA?[[740,0,'ally','full'],[800,1,'enemy','full']]:specs)){await p.setViewportSize({width:w,height:360});await p.waitForFunction(()=>m55QA.ready(),{},{timeout:90000});const init=await p.evaluate(([t,l,k])=>m55QA.set(t,l,k),[t,l,k]);
 const label=[w,l,t,k].join('-'),movie=!!process.env.EXTRA,trace=[];
 if(movie)fs.mkdirSync(path.join(out,label),{recursive:true});
 for(let i=0;i<(process.env.EXTRA?96:process.env.EDGE?96:96);i+=6){
  const rows=await p.evaluate(([i,m,n,q])=>Array.from({length:n},(_,j)=>m55QA.step(m&&i+j<96,q)),[i,movie,6,!!process.env.FAST]);for(const z of rows){if(z.jpg){fs.writeFileSync(path.join(out,label,String(trace.length).padStart(4,'0')+'.jpg'),Buffer.from(z.jpg,'base64'));delete z.jpg;} trace.push(z);}
 }
 assert.deepEqual(err,[]);assert.ok(trace.every(z=>z.errors===0));res.push({label,init,trace});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res));const at=trace.at(-1);console.log(label,JSON.stringify({pulses:at.pulses.length,stuns:at.stuns,flows:at.flows,normal:at.norm,draws:trace.filter(x=>x.draws.length).length}));}
 }finally{await b?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

