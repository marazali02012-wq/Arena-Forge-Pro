'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,orange=0,green=0,atlas=0,m46=0,loc=[],fallback=false,heal=null,acid=0;
 const fill=ctx.fill,paint=ctx.drawImage,glow=af327Glow;
 ctx.fill=function(...args){
   if(g&&['#6da644','#9ac853'].includes(this.fillStyle))m46++;
   return fill.apply(this,args);
 };
 ctx.drawImage=function(...args){
   if(g&&typeof afV310HydraAtlas!=='undefined'&&args[0]===afV310HydraAtlas)acid++;
   if(g&&typeof afV310CinderAtlas!=='undefined'&&args[0]===afV310CinderAtlas){
    atlas++;const t=this.getTransform();loc.push([t.e/ctx.canvas.width,t.f/ctx.canvas.height,args[1],this.globalAlpha]);
   }
   return paint.apply(this,args);
 };
 af327Glow=function(...args){
   if(g&&args[2]===3.2&&args[4]===.75){
    if(args[3]==='#ff9b46')orange++;
    if(args[3]==='#9cff6a')green++;
   }
   return glow.apply(this,args);
 };
 function unit(uid,team,lane,x,type='af37_kilicli_asker'){
   const h=heroStats(type);
   return {uid,team,heroType:type,lane,x,hp:500,maxHp:600,level:1,isHero:false,isRoster:true,speed:0,cd:1e5,
    attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:elapsed,showLabelUntil:0,
    facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 function marks(u){
   let b=u.dots?.burn,p=u.dots?.poison;
   const m=afM46Poison.get(u),vis=!!u._vis&&u.hp>0;
   return [u.uid,u.team,u.lane,u.x,u.hp,b?.until||0,b?.dps||0,b?.acc||0,p?.until||0,p?.dps||0,p?.acc||0,
    !!(m?.dot===p&&p&&p.source===m.u),u.absorb||0,vis,!!u._afBattleGhost];
 }
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310CinderAtlas==='undefined'||afV310CinderAtlas.complete)&&(typeof afV310HydraAtlas==='undefined'||afV310HydraAtlas.complete);},
  setup(arena,lane,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode=arena;gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x310276;let seed=0x310276;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   profile.towerFloor=mode==='dragon'?10:35;
   af36Run.level=20;af36Run.bossSpawned=false;
   for(const side of [af327S,af327E]){side.events=[];side.zones=[];side.think=1e5;side.unit=null;side.downUntil=null;for(const a of side.abil)a.cd=1e5;}
   const t=unit(1,'ally',lane,.53),decoy=unit(2,'enemy',(lane+1)%3,.49), extras=[];
   if(mode==='crowd'||mode==='fury'){for(let i=0;i<5;i++)extras.push(unit(3+i,'ally',lane,.46-i*.082));}
   if(mode==='shield'){t.absorb=900;t.absorbUntil=elapsed+4;}
   if(mode==='immune')t.immuneUntil=elapsed+5;
   if(mode==='fatal')t.hp=1;
   const m46=mode==='m46'?unit(40,'enemy',lane,.65,'af37_zehirci'):null;
   if(m46)m46._af285R=elapsed+.20;
   units=[t,decoy,...extras,...(m46?[m46]:[])];
   const spawned=af36ForceBoss(),boss=units.find(x=>x.isBoss);
   if(!boss)return {spawned,units:units.map(marks)};
   boss.uid=80;boss.cd=1e5;boss.speed=0;
   if(mode==='fury')boss.hp=Math.round(boss.maxHp*.40);
   if(mode==='m46')boss._afpBossNextAbilityAt=1e6;
   else boss._afpBossNextAbilityAt=elapsed+.44;  // isolate time to first genuine boss ability, not damage or cooldown.
   g={t,decoy,extras,boss,mode,errors:window.__arenaForgeTickErrors||0};heal=null;draw(.016);last=performance.now();lastPresentedFrame=last;
   return {spawned,boss:boss._afpBossArtKey,atk:boss._afpBossBaseAtk,phase:boss._afpBossPhase||0,lane,low:LOW_POWER_DEVICE,atlas:typeof afV310HydraAtlas!=='undefined'?afV310HydraAtlas.naturalWidth:0};
  },
  advance(){
    orange=green=atlas=m46=acid=0;loc=[];heal=null;enemyClock=0;eventClock=0;
    Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
    const t=g.t;
    if(g.mode==='healing'&&elapsed>=11.8&&!g.healed&&t.dots.poison){
      g.healed=true;heal=[af327HealUnit(t,20,t,true),af327HealUnit(t,80,g.decoy,true),!!t.dots.poison];
    }
    tick(last+40);stop();
    const hidra=units.filter(u=>u.hp>0&&u._vis&&u.dots?.poison?.until>elapsed&&u.dots.poison.key===undefined).length;
    return {now:elapsed,units:units.map(marks),t:marks(t),decoy:marks(g.decoy),heal,orange,green,acid,m46,hidra,
     hp:[t,...g.extras].map(u=>u.hp),poison:[t,...g.extras].map(u=>u.dots?.poison?.dps||0),phase:g.boss._afpBossPhase,
     next:g.boss._afpBossNextAbilityAt,pt:t._vis?[t._vis.x,t._vis.y,t._vis.top]:null,errors:(window.__arenaForgeTickErrors||0)-g.errors,pv:[allySharedHP,enemySharedHP]};
  },
  steps(n){return Array.from({length:n},()=>this.advance());},
  frame(){return ctx.canvas.toDataURL('image/jpeg',.91).split(',')[1];}
 };
})();\n`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const page=src.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());
  const rows=[],cases=['single','fury','crowd','healing','shield','immune','fatal','m46','dragon'];
  for(const arena of ['tower','sky'])for(const [i,mode] of cases.entries()){
   if(mode==='dragon'&&arena!=='tower')continue;
   if(process.env.ONLY&&!(arena==='tower'&&process.env.ONLY.split(',').includes(mode)))continue;
   const lane=i%3,width=(i%2)?800:740;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>dotQA.setup(...a),[arena,lane,mode]); assert.equal(pre.low,low);
   assert.ok(pre.spawned);assert.equal(pre.boss,mode==='dragon'?'boss.lava_dragon':'boss.venom_hydra');
   assert.equal(pre.atlas,changed&&!process.env.BROKEN?800:0);
   const tr=[];
   if(record&&arena==='tower'&&['single','crowd'].includes(mode)){
     const dst=path.join(out,mode);fs.mkdirSync(dst,{recursive:true});
     for(let f=0;f<115;f++){
      tr.push(await p.evaluate(()=>dotQA.advance()));
      if(f%2===0)fs.writeFileSync(path.join(dst,String(f/2).padStart(3,'0')+'.jpg'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
     }
   }else tr.push(...await p.evaluate(n=>dotQA.steps(n),115));
   const max=Math.max(...tr.map(f=>f.hidra)),h=tr.find(f=>f.heal)?.heal;
   console.log(arena,mode,'max doses',max,'hp',tr.at(-1).hp,'heal',h??null);
   if(!process.env.DEBUG){
    for(const f of tr){
      // The native boss tick runs after draw, so retained state can first paint on the next frame.
      if(f.hidra>0&&f.poison.every(x=>x===0))assert.fail('dose without state');
      if(mode!=='m46'&&f.hidra===0&&f.acid>0)assert.fail('visual persisted outside native state');
      if(mode==='m46'||mode==='dragon')assert.equal(f.acid,0);
      if(f.acid>0)assert.equal(f.green,0);
      assert.equal(f.errors,0);
      assert.equal(f.decoy[4],500);assert.equal(f.decoy[8],0);
    }
    const authored=changed&&!process.env.BROKEN;
    if(['single','fury','crowd','healing'].includes(mode)){
      assert.ok(max>0);
      assert.ok(tr.filter(f=>authored?f.acid:f.green).length>75);
      assert.ok(tr.some(f=>f.poison.some(x=>x===Math.max(1,pre.atk*(mode==='fury'?.26:.20)))));
      assert.equal(max,mode==='crowd'?4:mode==='fury'?5:1);
      assert.equal(tr.at(-1).hidra,0);
    }else assert.equal(max,0);
    if(mode==='healing')assert.ok(h&&h[0]===20&&h[1]===80&&h[2]===true,JSON.stringify(h));
    if(mode==='m46')assert.ok(tr.some(f=>f.t[11]&&f.m46>0));
    if(mode==='immune')assert.ok(tr.every(f=>f.t[4]===500));
   }
   rows.push({arena,lane,width,mode,pre,trace:tr});
   fs.writeFileSync(path.join(out,'matrix.json'),JSON.stringify(rows));
  }
  assert.deepEqual(errors,[]);console.log('SCENARIOS',rows.length,'STEPS',rows.reduce((n,r)=>n+r.trace.length,0));
 }finally{await b?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
