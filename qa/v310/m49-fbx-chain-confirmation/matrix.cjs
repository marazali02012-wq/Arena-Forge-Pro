'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,variant='stock']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
const probe=`
window.m49QA=(()=>{
 const id='afn_firtina_baglayici';let g,draws=[],poses=[],lastBad=0;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const hit=af285Dmg;af285Dmg=function(u,t,n,...a){const before=t.hp,b=t.absorb||0;const r=hit.call(this,u,t,n,...a);if(g&&u===g.a)g.hits.push([t.uid,n,before,t.hp,b,t.absorb||0,elapsed]);return r;};
 const heal=af327HealUnit;af327HealUnit=function(t,n,u,...arg){const b=t.hp;const r=heal.call(this,t,n,u,...arg);if(g&&u===g.a&&r>0)g.burn.push([t.uid,n,b,t.hp,Object.keys(t.dots||{}),elapsed]);return r;};
 const normal=af323ApplyHit;af323ApplyHit=function(u,t,n,...a){const b=t.hp;const r=normal.call(this,u,t,n,...a);if(g&&(u===g.a||u._af285SummonBy===g.a)&&t.hp<b)g.norm.push([u.uid,n,b,t.hp,elapsed,u._af285SummonBy===g.a]);return r;};
 const root=af264Root;af264Root=function(v,...a){const r=root.call(this,v,...a);if(g&&r)g.roots.push([v.uid,elapsed,v._af264RootUntil]);return r;};
 if(typeof afM49Charge==='function'){const f=afM49Charge;afM49Charge=(...a)=>{const r=f(...a);if(r)poses.push(r);return r;};}
 if(typeof afM49RootDraw==='function'){const f=afM49RootDraw;afM49RootDraw=(...a)=>{const r=f(...a);draws.push(...r);return r;};}
 if(typeof afM49Travel==='function'){const f=afM49Travel;afM49Travel=(a,p)=>{const r=f(a,p),w=afM49FX.get(a);if(w)draws.push(['arc',a.id,w.index,Boolean(w.confirmed),w.uid??null,w.d,w.root,Boolean(r),w.at]);return r;};}
 const unit=(heroType,team,lane,x,uid)=>{const s=heroStats(heroType),hp=uid===1?s.hp:1500;return {uid,heroType,team,lane,x,hp,maxHp:hp,atk:s.atk,speed:0,cd:1e6,attackPeriod:s.period,mass:s.mass,power:s.power,level:s.level,phase:0,isHero:false,isRoster:true,showLabelUntil:0,spawnedAt:elapsed,dots:{},facingDir:team==='ally'?1:-1,_af285R:uid===1?10:Infinity};};
 return {
 start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena')}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false}stop();return playing;},
 ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
 set(team,lane,kind){stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=eventClock=0;af330State=0x310025;let seed=0x310025;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
  const d=team==='ally'?1:-1,red=d===1?'enemy':'ally',x=d===1?.36:.64;
  const a=unit(id,team,lane,x,1),enemy=unit('af37_kilicli_asker',red,lane,x+d*.112,2),alt=unit('af37_kilicli_asker',red,lane,x+d*.210,3);
  const squad=[[-.029,10,-1],[-.061,11,-1],[-.094,12,-1],[-.123,13,-1],[.138,14,-1],[-.023,15,1],[-.166,16,-1]].map(([p,i,l])=>unit('af37_kilicli_asker',team,l<0?lane:(lane+1)%3,x+d*p,i));
  const more=[[.09,4],[.035,6],[.075,5]].map(([r,n])=>unit('af37_kilicli_asker',red,lane,x+d*r,n));
  enemy.hp=1500;enemy.atk=67;enemy.attackPeriod=.91;
  units=[a,enemy,alt,unit('af37_kilicli_asker',red,lane,x+d*.278,31),unit('af37_kilicli_asker',red,lane,x+d*.343,32),...squad,unit('af37_kilicli_asker',red,(lane+1)%3,x+d*.029,7)];
  for(const u of squad)u.hp=1500;
  if(kind==='one')units=units.filter(v=>![3,31,32].includes(v.uid));
  if(kind==='two')units=units.filter(v=>![31,32].includes(v.uid));
  if(kind==='nearOnly')units=units.filter(v=>![3,31,32].includes(v.uid));
  if(kind==='nearOnly')enemy.x=x+d*.37;
  if(kind==='killfirst')enemy.hp=1;
  if(kind==='immune')enemy.immuneUntil=25;
  if(kind==='blockedroot')enemy._af264RootGate=25;
  if(kind==='allimmune'){for(const v of units)if(v.team!==team)v.immuneUntil=25;}
  if(kind==='ward'){enemy.absorb=80;enemy.absorbUntil=25;}

  if(kind==='normal'){af332B.ally.hero=af332B.enemy.hero='terrin';a._af285R=Infinity;a.cd=.09;enemy.x=x+d*.045;}
  if(kind==='boss')enemy.isBoss=true;
  if(kind==='death'){a.hp=1;enemy.x=x+d*.025;enemy.atk=150;enemy.cd=.07;a._af285R=Infinity;}
  af285Lite=()=>kind==='lite';
  g={a,enemy,alt,kind,d,x,roots:[],hits:[],burn:[],norm:[],moved:false};lastBad=window.__arenaForgeTickErrors||0;last=lastPresentedFrame=performance.now();draw(.016);return [a.atk,x,a._af321?.K?.name,a._af321?.K?.rig?.f??null];
 },
 step(save,quick){stop();enemyClock=eventClock=0;draws=[];poses=[];const {a,enemy,kind,d,x}=g;
  if((a._af285S|0)===1&&kind==='stun')a.stunUntil=elapsed+1.7;
  if(!g.moved&&(a._af285S|0)===2){
   if(kind==='escape'){enemy.lane=(enemy.lane+1)%3;g.moved=true;}
   if(kind==='origin'){a.lane=(a.lane+1)%3;a.x=x-d*.33;g.moved=true;}
   if(kind==='range'){enemy.x=x+d*.34;g.moved=true;}
  }
  if(!g.moved&&kind==='lateescape'&&g.hits.length===1){g.alt.lane=(g.alt.lane+1)%3;g.moved=true;}
  if(!g.moved&&kind==='latekill'&&g.hits.length===1){g.alt.hp=0;g.moved=true;}

  const old=draw;if(quick)draw=()=>{};
  try{tick(last+40);}finally{draw=old;}
  stop();
  const state={t:elapsed,phase:a._af285S||0,units:units.map(u=>[u.uid,u.x,u.hp,u.absorb||0,u.lane,u._af264RootUntil||0,Object.entries(u.dots||{}).map(([k,v])=>[k,v.dps,v.until,v.team,v.key,v.acc,v.tick,v.source?.uid])]),roots:g.roots.slice(),heals:g.burn.slice(),hits:g.hits.slice(),norm:g.norm.slice(),fx:af285Fx.filter(f=>f.card===id&&['chain_hop','lib','sheetfx'].includes(f.k)).map(f=>[f.id,f.k,f.lane,f.x0,f.x1??null,f.t0,f.life,f.a,f.b]),draws:draws.slice(),poses:poses.slice(),fk:a._af321?.P?.m49Pose?.slice()??null,errors:(window.__arenaForgeTickErrors||0)-lastBad};
  if(save)state.jpg=(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.93).split(',')[1];
  return state;
 }
 };
})();`;
const html=src.replace(marker,probe+marker);
(async()=>{fs.mkdirSync(out,{recursive:true});const srv=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(html)});await new Promise(r=>srv.listen(0,'127.0.0.1',r));let b;
 try{b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});const p=await b.newPage({viewport:{width:740,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e)));await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+srv.address().port,{waitUntil:'domcontentloaded',timeout:180000});await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.m49QA,{},{timeout:90000});const guest=p.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});assert.equal(await p.evaluate(()=>m49QA.start()),true);
 const sel=[[740,0,'ally'],[740,1,'enemy'],[740,2,'ally'],[800,1,'enemy']], specs=[...[[740,0],[740,1],[740,2],[800,1]].flatMap(([w,l])=>['ally','enemy'].map(t=>[w,l,t,'full'])),...['normal','lite','one','two','boss','ward','immune','blockedroot','allimmune','killfirst','lateescape','latekill','nearOnly','stun','death'].flatMap(k=>sel.slice(0,k==='normal'||k==='lite'?4:2).map(z=>[...z,k]))];
 const res=[];for(const [w,l,t,k] of (process.env.SMOKE?specs.slice(0,1):process.env.EDGE?specs.filter(([w,l,t,k])=>l===0&&t==='ally'&&['immune','one','killfirst','allimmune','lateescape','latekill'].includes(k)):process.env.EXTRA?[[740,0,'ally','full'],[800,1,'enemy','full']]:specs)){await p.setViewportSize({width:w,height:360});await p.waitForFunction(()=>m49QA.ready(),{},{timeout:90000});const init=await p.evaluate(([t,l,k])=>m49QA.set(t,l,k),[t,l,k]);
 const label=[w,l,t,k].join('-'),movie=!!process.env.EXTRA,trace=[];
 if(movie)fs.mkdirSync(path.join(out,label),{recursive:true});
 for(let i=0;i<(process.env.EXTRA?78:process.env.EDGE?54:78);i+=6){
  const rows=await p.evaluate(([i,m,n,q])=>Array.from({length:n},(_,j)=>m49QA.step(m&&i+j<72,q)),[i,movie,6,!!process.env.FAST]);for(const z of rows){if(z.jpg){fs.writeFileSync(path.join(out,label,String(trace.length).padStart(4,'0')+'.jpg'),Buffer.from(z.jpg,'base64'));delete z.jpg;} trace.push(z);}
 }
 assert.deepEqual(err,[]);assert.ok(trace.every(z=>z.errors===0));res.push({label,init,trace});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res));const tail=trace.at(-1),at=trace.find(z=>z.fx.length);console.log(label,JSON.stringify({hit:tail.hits,normal:tail.norm,fx:at?.fx,poison:trace.find(z=>z.units.some(u=>u[6].length))?.units.filter(u=>u[6].length),roots:tail.roots,draws:trace.filter(x=>x.draws.length).length}));}
 }finally{await b?.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});

