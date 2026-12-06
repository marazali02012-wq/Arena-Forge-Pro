'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,variant='stock']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
const probe=`
window.m59QA=(()=>{
 const id='afn_zincir_kiran';let g,draws=[],poses=[],lastBad=0;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const hit=af285Dmg;af285Dmg=function(u,t,n,...a){const before=t.hp,b=t.absorb||0;const r=hit.call(this,u,t,n,...a);if(g&&u===g.a)g.hits.push([t.uid,n,before,t.hp,b,t.absorb||0,elapsed]);return r;};
 const pull=af285PullStart;af285PullStart=function(u,t,n,f,d){const r=pull.call(this,u,t,n,f,d);if(g&&u===g.a)g.pulls.push([t.uid,t.x,d,n,r,elapsed]);return r;};
 const delay=af285Delay;af285Delay=function(u,t,n){const r=delay.call(this,u,t,n);if(g&&u===g.a)g.delays.push([t.uid,n,elapsed]);return r;};
 const cast=AF285_DEFS[id].onCast;AF285_DEFS[id].onCast=function(u,c){if(g&&u===g.a)g.flows.push([u.uid,elapsed,u.lane,u.x,c.x,this.cast]);return cast.call(this,u,c);};
 const normal=af323ApplyHit;af323ApplyHit=function(u,t,n,...a){const b=t.hp;const r=normal.call(this,u,t,n,...a);if(g&&(u===g.a||u._af285SummonBy===g.a)&&t.hp<b)g.norm.push([u.uid,n,b,t.hp,elapsed,u._af285SummonBy===g.a]);return r;};
 if(typeof afM59Draw==='function'){const f=afM59Draw;afM59Draw=()=>{const r=f();draws.push(...r);return r;};}
 const unit=(heroType,team,lane,x,uid)=>{const s=heroStats(heroType),hp=uid===1?s.hp:1500;return {uid,heroType,team,lane,x,hp,maxHp:hp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};};
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,kind){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=eventClock=0;af330State=0x310025;let seed=0x310025;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const d=team==='ally'?1:-1,red=d===1?'enemy':'ally',x=d===1?.36:.64;
  const a=unit(id,team,lane,x,1),enemy=unit('af37_kilicli_asker',red,lane,x+d*.226,2),alt=unit('af37_kilicli_asker',red,lane,x+d*.288,3);
  const squad=[[-.029,10,-1],[-.061,11,-1],[-.094,12,-1],[-.123,13,-1],[.138,14,-1],[-.023,15,1],[-.166,16,-1]].map(([p,i,l])=>unit('af37_kilicli_asker',team,l<0?lane:(lane+1)%3,x+d*p,i));
  const more=[[.09,4],[.035,6],[.075,5]].map(([r,n])=>unit('af37_kilicli_asker',red,lane,x+d*r,n));
  enemy.hp=enemy.maxHp=kind==='heavy'?1500:180;enemy.atk=67;enemy.attackPeriod=.91;
  units=[a,enemy,alt,unit('af37_kilicli_asker',red,lane,x+d*.267,31),unit('af37_kilicli_asker',red,lane,x+d*.301,32),...squad,unit('af37_kilicli_asker',red,(lane+1)%3,x+d*.029,7)];
  for(const u of squad)u.hp=1500;
  if(kind==='normal'){af332B.ally.hero=af332B.enemy.hero='terrin';a._af285R=Infinity;a.cd=.09;enemy.x=x+d*.045;}
  if(kind==='immune')enemy.immuneUntil=25;
  if(['immune','boss','gate','barrier','near','notarget','death'].includes(kind))units=units.filter(v=>![3,31,32].includes(v.uid));
  if(kind==='notarget')enemy.x=x+d*.44;
  if(kind==='shield'){enemy.absorb=80;enemy.absorbUntil=25;}
  if(kind==='blocker'||kind==='ward'||kind==='immuneStop'){const block=unit(kind==='ward'?'af37_agir_zirhli':'af37_kilicli_asker',red,lane,x+d*.088,4);if(kind==='ward')block._af285Ward=25;if(kind==='immuneStop')block.immuneUntil=25;units.push(block);}
  if(kind==='boss')enemy.isBoss=true;
  if(kind==='gate')enemy._af285DragEnd=25;
  if(kind==='near'){enemy.x=x+d*.060;units=units.filter(v=>![3,31,32].includes(v.uid));}
  if(kind==='barrier')enemy.isBarrier=true;
  if(kind==='empty'){enemy.x=x+d*.39;alt.x=x+d*.42;units=units.filter(v=>![31,32].includes(v.uid));}
  if(kind==='death'){a.hp=1;enemy.x=x+d*.025;enemy.atk=150;enemy.cd=.07;a._af285R=Infinity;}
  af285Lite=()=>kind==='lite';
  g={a,enemy,alt,kind,d,x,squad,flows:[],pulls:[],delays:[],hits:[],burn:[],norm:[],moved:false};lastBad=window.__arenaForgeTickErrors||0;last=lastPresentedFrame=performance.now();draw(.016);return [a.atk,x,a._af321?.K?.name,a._af321?.K?.rig?.f??null];
 },
 step(save,quick){stop();enemyClock=eventClock=0;draws=[];poses=[];const {a,enemy,kind,d,x}=g;
  if((a._af285S|0)===1&&kind==='stun')a.stunUntil=elapsed+1.7;
  if(!g.moved&&(a._af285S|0)===2){
    if(kind==='origin'){a.x=x-d*.34;a.lane=(a.lane+1)%3;g.moved=true;}
    if(kind==='escape'){enemy.lane=(a.lane+1)%3;g.moved=true;}
    if(kind==='both'){enemy.lane=a.lane=(a.lane+1)%3;g.moved=true;}
    if(kind==='range'){enemy.x=x+d*.50;g.moved=true;}
    if(kind==='flightStun'){a.stunUntil=elapsed+1.7;g.moved=true;}
    if(kind==='dies'){enemy.hp=0;g.moved=true;}
  }
  if(!g.moved&&(kind==='midEscape'||kind==='midStun'||kind==='midBoth')&&g.pulls.some(x=>x[4]&&elapsed>x[5]+.075)){
   if(kind==='midEscape')enemy.lane=(enemy.lane+1)%3;else if(kind==='midBoth')enemy.lane=a.lane=(a.lane+1)%3;else a.stunUntil=elapsed+1.4;g.moved=true;
  }
  const old=draw;if(quick)draw=()=>{};
  try{tick(last+40);}finally{draw=old;}
  stop();
  const state={t:elapsed,phase:a._af285S||0,units:units.map(u=>[u.uid,u.x,u.hp,u.absorb||0,u.lane,u._af285DragEnd||0,u._af285PullUntil||0,u.isBarrier?1:0,u._afp177CaptiveBy?.uid||0,u._afp177CaptiveUntil||0,Object.entries(u.dots||{}).map(([k,v])=>[k,v.dps,v.until,v.team,v.key,v.acc,v.tick,v.source?.uid])]),flows:g.flows.slice(),pulls:g.pulls.slice(),delays:g.delays.slice(),hits:g.hits.slice(),norm:g.norm.slice(),nativeFlight:(a._af285C?.data?.hook&&a._af285S===AF285_CAST&&!a._af285C.done)?[a._af285C.lane,a._af285C.data.hook.from,a._af285C.data.hook.x,a._af285C.data.hook.at,a._af285C.data.hook.end]:null,fx:af285Fx.filter(f=>f.card===id&&['af310_hook_flight','ability_burst','ability_result','pull_line','lib','sheetfx','label'].includes(f.k)).map(f=>[f.id,f.k,f.lane,f.x0,f.x1??null,f.t0,f.life,f.a,f.b]),draws:draws.slice(),poses:poses.slice(),fk:a._af321?.P?.m54Pose?.slice()??null,errors:(window.__arenaForgeTickErrors||0)-lastBad};
  if(save)state.jpg=(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.93).split(',')[1];
  return state;
 }
 };
})();`;
const html=src.replace(marker,probe+marker);
(async()=>{fs.mkdirSync(out,{recursive:true});const srv=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});await new Promise(r=>srv.listen(0,'127.0.0.1',r));let b;
 try{b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});const p=await b.newPage({viewport:{width:740,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'domcontentloaded',timeout:180000});await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.m59QA,{},{timeout:90000});const guest=p.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});assert.equal(await p.evaluate(()=>m59QA.start()),true);
 const extras=[[740,0,'ally','consume'],[800,1,'enemy','consume'],[740,2,'ally','expiry'],[800,1,'enemy','expiry']];
 const sel=[[740,0,'ally'],[740,1,'enemy'],[740,2,'ally'],[800,1,'enemy']], specs=[...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),...['normal','lite','boss','immune','gate','barrier','escape','range','dies','origin','empty','stun','death','midEscape','midStun','near','heavy','both','midBoth','shield','notarget','blocker','ward','immuneStop','flightStun'].flatMap(k=>sel.slice(0,k==='normal'||k==='lite'?4:2).map(z=>[...z,k]))];
 const res=[];for(const [w,l,t,k] of (process.env.ONLY_ESCAPE?specs.filter(([w,l,t,k])=>k==='escape'&&(!process.env.EDGE||l===0)):process.env.SMOKE?specs.slice(0,1):process.env.EDGE?specs.filter(([w,l,t,k])=>l===0&&t==='ally'&&['gate','boss','escape','both','midEscape','midBoth','blocker','ward','immuneStop','flightStun','shield'].includes(k)):process.env.EXTRA?[[740,0,'ally','full'],[800,1,'enemy','full']]:specs)){await p.setViewportSize({width:w,height:360});await p.waitForFunction(()=>m59QA.ready(),{},{timeout:90000});const init=await p.evaluate(([t,l,k])=>m59QA.set(t,l,k),[t,l,k]);
 const label=[w,l,t,k].join('-'),movie=!!process.env.EXTRA,trace=[];
 if(movie)fs.mkdirSync(path.join(out,label),{recursive:true});
 for(let i=0;i<90;i+=6){
  const rows=await p.evaluate(([i,m,n,q])=>Array.from({length:n},(_,j)=>m59QA.step(m&&i+j<90,q)),[i,movie,6,!!process.env.FAST]);for(const z of rows){if(z.jpg){fs.writeFileSync(path.join(out,label,String(trace.length).padStart(4,'0')+'.jpg'),Buffer.from(z.jpg,'base64'));delete z.jpg;} trace.push(z);}
 }
 assert.deepEqual(err,[]);assert.ok(trace.every(z=>z.errors===0));res.push({label,init,trace});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res));const tail=trace.at(-1),at=trace.find(z=>z.fx.length);console.log(label,JSON.stringify({hit:tail.hits,normal:tail.norm,fx:at?.fx,poison:trace.find(z=>z.units.some(u=>u[8].length))?.units.filter(u=>u[6].length),pulls:tail.pulls,delays:tail.delays,flows:tail.flows,draws:trace.filter(x=>x.draws.length).length}));}
 }finally{await b?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

