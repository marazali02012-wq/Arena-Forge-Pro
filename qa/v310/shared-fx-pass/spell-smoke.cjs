'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afSharedSpellQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 function make(uid,team,lane,x){
   const id='af37_kilicli_asker',s=heroStats(id);
   return {uid,team,lane,x,hp:700,maxHp:1000,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:1e5,attackPeriod:s.period,
    phase:0,heroType:id,level:1,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};
 }
 const state=u=>[u.hp,u.x,u.absorb||0,u.slowUntil||0,u.stunUntil||0,u.growUntil||0,u.immuneUntil||0,u.rootUntil||0,u.vulnUntil||0,u._af327BuffUntil||0,Object.keys(u.dots||{}).length];
 let cur,seed,stash,contactStroke=0,contactFacet=0;
 const facetColors=new Set(['#b5f8ff','#317889','#154252','#64bbce']);
 const fill=CanvasRenderingContext2D.prototype.fill;
 CanvasRenderingContext2D.prototype.fill=function(...a){
  if(cur&&this===ctx&&facetColors.has(this.fillStyle))contactFacet++;
  return fill.apply(this,a);
 };
 const stroke=CanvasRenderingContext2D.prototype.stroke;
 CanvasRenderingContext2D.prototype.stroke=function(...a){
  if(cur&&this===ctx&&this.strokeStyle==='#86c5ff')contactStroke++;
  return stroke.apply(this,a);
 };
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();
   if(!playing||!af327S||!af327E)throw Error('no engine');
   stash=[allySharedHP,enemySharedHP];},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  list(){return Object.entries(AF332_HEROES).flatMap(([h,d])=>d.spells.map(id=>[h,id]));},
  reserves(){const current=new Set(this.list().map(r=>r[1]));return Object.keys(AF332_SPELLS).filter(id=>!current.has(id));},
  setup(h,id,team,lane,lv){
   stop();battlePaused=false;playing=true;gameSpeed=1;elapsed=10;
   seed=0x310332;af330State=seed;window.__afSeed=seed;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   enemyClock=0;eventClock=0;af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   const foe=team==='ally'?'enemy':'ally',d=team==='ally'?1:-1;
   const side=af332MakeSide(team,h,70,null,[id],{[id]:lv}),other=af332MakeSide(foe,h,70,null,[id],{[id]:lv});
   side.abil[0].cd=0;other.abil[0].cd=1e5;side.think=other.think=1e5;
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;
   af327S.fx=[];af327E.fx=af327S.fx;
   if(af332B){for(const t of ['ally','enemy'])if(af332B[t])Object.assign(af332B[t],{spellMul:1,spellDmg:0,support:0,ccDur:0,spellCd:0,portalRegen:0});}
   allySharedHP=stash[0];enemySharedHP=stash[1];
   const refs=[make(1,team,lane,.5-.025*d),make(2,foe,lane,.5+.025*d),make(3,foe,lane,.5+.065*d),
      make(4,foe,(lane+1)%3,.5+.025*d),make(5,team,(lane+1)%3,.5-.025*d)];
   units=[...refs];
   cur={side,refs,errors:window.__arenaForgeTickErrors||0};
   draw(.016);last=performance.now();lastPresentedFrame=last;
   const sp=side.abil[0].sp,kind=af332Kind(sp),aim=sp.aim;
   const x=kind==='support'?refs[0].x:refs[1].x;
   if(!af327Cast(0,lane,x,side))throw Error(id+' cast failed: '+af327CastWhy(0,lane,side));
   cur.ev=side.events.at(-1);
   return {name:sp.n,kind,aim:cur.ev.sp.aim,delay:cur.ev.t1-cur.ev.t0,fx:af327S.fx.at(-1)?.kind,cd:side.abil[0].cd,
     origin:cur.ev.sx,target:cur.ev.x,ops:cur.ev.sp.ops.map(o=>o.k),initial:refs.map(state)};
  },
  shieldHit(mode){
   const [warded,attacker]=cur.refs;
   if(mode==='bare')warded.absorb=0;
   if(mode==='immune')warded.immuneUntil=elapsed+2;
   const before={hp:warded.hp,absorb:warded.absorb||0,forUntil:warded.absorbUntil||0};
   contactStroke=contactFacet=0;draw(.016);const beforeStroke=contactStroke,beforeFacet=contactFacet;
   const dealt=af327DealDamage(warded,mode==='partial'?105:20,{source:attacker,team:attacker.team,kind:'hit',key:attacker.heroType});
   contactStroke=contactFacet=0;draw(.016);const afterStroke=contactStroke,afterFacet=contactFacet;
   return {before,beforeStroke,afterStroke,beforeFacet,afterFacet,low:LOW_POWER_DEVICE,dealt,after:{hp:warded.hp,absorb:warded.absorb||0,kind:warded._af263CueKind,duration:(warded._af263CueUntil||0)-elapsed}};
  },
  frame(){return ctx.canvas.toDataURL('image/jpeg',.88).split(',')[1];},
  advance(n){for(let i=0;i<n;i++){enemyClock=0;eventClock=0;tick(last+40);stop();}
    return {t:elapsed,done:!!cur.ev.done,dealt:cur.ev.dealt,hits:cur.ev.hits,st:cur.refs.map(state),sideZones:cur.side.zones.length,
     spawned:units.filter(u=>!cur.refs.includes(u)).map(u=>[u.team,u.lane,u.heroType,!!u.isBarrier]),errors:(window.__arenaForgeTickErrors||0)-cur.errors,
     active:af327S.fx.map(x=>x.kind).slice(-12)};
  }
 };
})();\n`;
(async()=>{
 const src=fs.readFileSync(html,'utf8');assert.equal(src.split(marker).length,2);
 const instrumented=src.replace(marker,probe+marker);
 const server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(instrumented);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];
  p.on('pageerror',e=>errors.push(String(e)));p.on('console',e=>{if(e.type()==='error'&&/AF334|resolve|\[v3\./i.test(e.text()))errors.push(e.text());});
  await p.addInitScript(low=>{
   localStorage.setItem('afpFtueOffV1','1');
   if(low)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));
   else{Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});}
  },process.env.LOW==='1');
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady===true&&window.afSharedSpellQA);
  const guest=p.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await p.evaluate(()=>afSharedSpellQA.begin());await p.waitForFunction(()=>afSharedSpellQA.ready());
  const list=await p.evaluate(()=>afSharedSpellQA.list());assert.equal(list.length,25);assert.equal(new Set(list.map(x=>x[1])).size,25);
  const rows=[], contacts=[];console.log('RESERVES',await p.evaluate(()=>afSharedSpellQA.reserves()));
  for(const [h,id] of list)for(const [team,lane,lv] of [['ally',0,1],['enemy',2,7]]){
   if(process.env.ONE&&id!==process.env.ONE)continue;
   const pre=await p.evaluate(a=>afSharedSpellQA.setup(...a),[h,id,team,lane,lv]);
   assert.ok(pre.fx&&pre.cd>0&&pre.delay>0,[id,team,JSON.stringify(pre)].join(' '));
   assert.equal(pre.origin,team==='ally'?.015:.985);
   const checkpoints=[];
   const impact=Math.ceil(pre.delay/.04);
   let taken=0;
   for(const [label,target] of [['travel',Math.max(1,Math.floor(impact*.7))],['contact',impact+2],['after',impact+20]]){
    const st=await p.evaluate(n=>afSharedSpellQA.advance(n),target-taken);taken=target;checkpoints.push({label,...st});
    if(team==='ally'||process.env.ONE){
      const data=await p.evaluate(()=>afSharedSpellQA.frame());
      fs.writeFileSync(path.join(out,id+'-'+team+'-'+label+'.jpg'),Buffer.from(data,'base64'));
    }
   }
   assert.ok(checkpoints[1].done&&checkpoints[2].done&&checkpoints.every(s=>s.errors===0),JSON.stringify({id,team,checkpoints}));
   if(id==='va_wind'){
     for(const mode of ['absorb','partial','bare','immune']){
       if(mode!=='absorb'){
         await p.evaluate(a=>afSharedSpellQA.setup(...a),[h,id,team,lane,lv]);
         await p.evaluate(n=>afSharedSpellQA.advance(n),impact+20);
       }
       const cs=await p.evaluate(mode=>afSharedSpellQA.shieldHit(mode),mode);
       const visual=mode==='absorb'||mode==='partial',candidate=process.env.CANDIDATE==='1';
       if(visual)assert.ok(cs.before.absorb>0&&cs.after.absorb<cs.before.absorb&&cs.after.kind==='absorb'&&Math.abs(cs.after.duration-.45)<1e-8,JSON.stringify(cs));
       if(mode==='absorb'||mode==='immune')assert.ok(cs.dealt===0&&cs.before.hp===cs.after.hp,JSON.stringify(cs));
       if(mode==='partial'||mode==='bare')assert.ok(cs.dealt>0&&cs.before.hp-cs.after.hp===cs.dealt,JSON.stringify(cs));
       assert.equal(cs.afterStroke>cs.beforeStroke,visual&&!candidate,JSON.stringify(cs));
       assert.equal(cs.low,process.env.LOW==='1');
       assert.equal(cs.afterFacet-cs.beforeFacet,visual&&candidate?(cs.low?8:12):0,JSON.stringify(cs));
       contacts.push({id,team,lane,lv,mode,...cs});
       if(mode==='absorb'){
         const scene=path.join(out,team+'-contact');fs.mkdirSync(scene,{recursive:true});
         for(let i=0;i<16;i++){
           const data=await p.evaluate(()=>afSharedSpellQA.frame());
           fs.writeFileSync(path.join(scene,String(i).padStart(3,'0')+'.jpg'),Buffer.from(data,'base64'));
           await p.evaluate(()=>afSharedSpellQA.advance(1));
         }
       }
     }
     fs.writeFileSync(path.join(out,'absorb-contact.json'),JSON.stringify(contacts,null,2)+'\n');
   }
   rows.push({id,team,lane,lv,pre,checkpoints}); console.log(id,team,pre.fx,pre.ops.join(','),checkpoints.at(-1).dealt);
   fs.writeFileSync(path.join(out,'casts.json'),JSON.stringify(rows,null,2)+'\n');
  }
  assert.deepEqual(errors,[]);console.log('CASTS',rows.length);
 }finally{await b?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
