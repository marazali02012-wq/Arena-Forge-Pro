'use strict';
// 310-01 ability preservation audit: controlled 2v2/3v3 fixtures in the actual
// game's ability scheduler. No direct def.impact invocation or production change.
// These are not full matches; group interactions, card text and rendering need review.
const assert=require('node:assert/strict');
const {createServer}=require('node:http');
const {readFileSync,writeFileSync,mkdirSync}=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const out=process.argv[2]||'m01-drag-evidence';
mkdirSync(out,{recursive:true});
const base=readFileSync(path.resolve(__dirname,'../app/src/main/assets/www/index.html'),'utf8');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(base.split(marker).length,2);
const probe = `
window.af310AbilityAudit=(()=>{
  let current=null,groupAudit=null;
  // Observe every ordinary movement entry point while the real group tick runs.
  // A special ability may legitimately reposition units outside these functions.
  function observeMovement(name,fn){
    return function(u,...args){
      const g=groupAudit;
      if(!g||!u||!g.movement)return fn.call(this,u,...args);
      const m=g.movement[name],from=u.x,lane=u.lane;
      const excluded=v=>af264Hidden(v)||af264Buried(v)||afp179IsBuried(v)||v._afp177CaptiveBy;
      const rivals=excluded(u)?[]:units.filter(v=>v!==u&&v.hp>0&&v.team!==u.team&&v.lane===lane&&!v.isBarrier&&!excluded(v)).map(v=>({x:v.x,type:v.heroType||v.enemyType}));
      const result=fn.call(this,u,...args);
      m.calls++;
      if(rivals.length)m.opposed++;
      for(const v of rivals)if((v.x-from)*(v.x-u.x)<0)m.crossings.push({t:elapsed,type:u.heroType||u.enemyType,team:u.team,lane,from,to:u.x,rival:v});
      return result;
    };
  }
  moveUnitWithSpacing=observeMovement('ordinary',moveUnitWithSpacing);
  af305HoldLine=observeMovement('portalHold',af305HoldLine);
  af331MarchOut=observeMovement('portalExit',af331MarchOut);

  const originalLabel=AF285_VFX.label;
  AF285_VFX.label=function(f,p){
    const g=groupAudit;
    if(!g||f.card!=='af37_kilicli_asker')return originalLabel.apply(this,arguments);
    const originalRect=ctx.fillRect;
    ctx.fillRect=function(x,y,w,h){
      const near=units.filter(v=>v&&v.hp>0&&v.heroType===f.card&&v.team===f.team&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.12).map(af285Pos);
      const head=near.length?Math.min(...near.map(v=>v.y-Math.max(v.top||0,v.px||0))):null;
      (g.labelDraws||(g.labelDraws=[])).push({age:elapsed-f.t0,head,bottom:y+h,top:y,clearance:head==null?null:head-y-h});
      return originalRect.call(this,x,y,w,h);
    };
    try{return originalLabel.apply(this,arguments);}finally{ctx.fillRect=originalRect;}
  };
  const originalStat=af285Stat;
  af285Stat=function(type,key,n){if(current&&current.id===type)current.stats[key]=(current.stats[key]||0)+(n==null?1:n);if(groupAudit){const row=groupAudit.stats[type]||(groupAudit.stats[type]={});row[key]=(row[key]||0)+(n==null?1:n);}return originalStat.apply(this,arguments);};
  const originalEmit=af285Emit;
  af285Emit=function(k,u,o){const result=originalEmit.apply(this,arguments);if(current&&u===current.actor&&current.fx.length<100)current.fx.push({t:elapsed,k,detail:o?.a});return result;};
  const originalDamage=af327DealDamage;
  af327DealDamage=function(v,amount,o){const before=v?.hp;const d=originalDamage.apply(this,arguments);if(current&&(o?.source?.heroType===current.id||v===current.actor||o?.source?._af285SummonBy===current.actor))current.damage.push({t:elapsed,source:o?.source?.heroType,target:v?.heroType,team:v?.team,kind:o?.kind,before,after:v?.hp,dealt:d});return d;};
  const roster=AF59_SELECTED_IDS.slice();
  const snapshot=u=>({uid:u.uid,type:u.heroType,team:u.team,lane:u.lane,x:u.x,hp:u.hp,maxHp:u.maxHp,shield:u.absorb||0,phase:u._af285S||0,ready:u._af285R,stun:u.stunUntil||0,slow:u.slowUntil||0,root:u._af264RootUntil||0,buff:u.buffUntil||0,dots:Object.keys(u.dots||{}),flags:Object.fromEntries(Object.entries(u).filter(([k,v])=>/^(?:_af285|_af290|_afp177|_af264|_af267)/.test(k)&&!/^_af285(?:S|A|B|N|R|X|L)$/.test(k)&&typeof v==='number'&&Number.isFinite(v))),summon:!!u.isSummon});
  function make(id,team,x,lane,uid){
    const s=heroStats(id);
    return {uid,team,lane,x,hp:s.hp,maxHp:s.hp,speed:s.speed,mass:s.mass,power:s.power,atk:s.atk,cd:0,attackPeriod:s.period,phase:0,heroType:id,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:elapsed+1,facingDir:team==='ally'?1:-1,dots:{}};
  }
  function setup(id,groupSize,side,lane){
    if(af316Raf)cancelAnimationFrame(af316Raf);
    playing=true;battlePaused=false;gameMode='arena';elapsed=10;
    window.__AFPOnlineContext=null;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];
    const dir=side==='ally'?1:-1,foe=side==='ally'?'enemy':'ally',at=.44;
    const u=make(id,side,at,lane,1),def=af285Def(u);
    if(!def)throw Error('missing actual definition '+id);
    // Long-range hooks, marks and travel need actual distance. Near units
    // use their real range; two wounded allies allow support skills to choose.
    const far=['af37_kesifci','afn_kirik_kuklaci','afn_zincir_kiran','afn_sicrayan_kocbasi','afn_toprak_yarici','afn_bulut_dalgici','af37_golge_suikastci'].includes(id);
    const gap=far?.125:Math.min(.065,Math.max(.025,unitAttackRange(u)*.72));
    const mate=make('af37_kilicli_asker',side,at+dir*.009,lane,2);
    const e=make(id==='afn_sedef_pervane'?'af37_orman_okcu':'af37_kilicli_asker',foe,at+dir*gap,lane,3);
    const e2=make('af37_orman_okcu',foe,at+dir*(gap+.04),lane,4);
    const friends=[mate],enemies=[e,e2];
    if(groupSize===3){friends.push(make('af37_cuce_savasci',side,at-dir*.035,lane,5));enemies.push(make('af37_agir_zirhli',foe,at+dir*(gap+.07),lane,6));}
    mate.hp=Math.max(1,mate.maxHp*.32);u.hp=Math.max(1,u.maxHp*.68);e2.hp=Math.max(1,e2.maxHp*.45);
    if(friends[1])friends[1].hp=Math.max(1,friends[1].maxHp*.55);
    e._afTgt=u;
    // Fixture isolation: only focal card may automatically cast in this run.
    // Other real units stay available as targets, partners, shields and heal recipients.
    // Their own ability lifecycle is tested separately as the focal card.
    for(const v of [...friends,...enemies])v._af285R=Infinity;
    units=[u,...friends,...enemies.slice(0,groupSize)];
    const before=units.map(snapshot);
    current={id,actor:u,groupSize,side,lane,ability:def.name,description:def.desc,cd:def.cd,first:def.first,stats:{},fx:[],damage:[],before,phases:[],plans:[],special:{},issues:[]};
    if(id==='af37_nekromanci'){
      // Create a real death event using the normal damage/death handlers, not a fake soul.
      const corpse=make('af37_kilicli_asker',foe,at+dir*.07,lane,9);
      units.push(corpse);af327DealDamage(corpse,corpse.maxHp*20,{source:mate,team:side,kind:'hit'});
      af285Death(corpse);current.special.soulCreated=AF285_SOULS.some(s=>s.team===foe&&s.lane===lane);
      units=units.filter(v=>v!==corpse);
    }
    if(id==='afn_kapi_ustasi'){
      const p=af285Portal(u);if(side==='ally'){allySharedHP=p.max-30;allyLaneHP.fill(allySharedHP);}else{enemySharedHP=p.max-30;enemyLaneHP.fill(enemySharedHP);}
      current.special.portalBefore=af285Portal(u).hp;
    }
    current.plans.push({at:elapsed,hasPlan:!!def.plan(u,false)});
    return {id,ability:def.name,description:def.desc,groupSize,side,lane};
  }
  function step(){
    const c=current,u=c.actor,def=af285Def(u);
    const old=u._af285S||0;
    elapsed+=.04;
    afp177Step(.04);afp179Step(.04);af264Step();af285Step(.04);
    if(idIsDeath(c.id)&&!c.special.deathTriggered&&elapsed>=10.7){
      const e=units.find(v=>v.team!==u.team&&v.hp>0);
      af327DealDamage(u,u.maxHp*40,{source:e,team:e.team,kind:'hit'});
      af285Death(u);c.special.deathTriggered=true;
      const first=JSON.stringify(c.damage);af285Death(u);c.special.deathIdempotent=first===JSON.stringify(c.damage);
    }
    if(c.id==='af37_samuray'&&(u._af285CounterUntil||0)>elapsed&&!c.special.counterTriggered){
      const e=units.filter(v=>v.team!==u.team&&!af323IsShooter(v)&&v.hp>0&&af285ValidTarget(u,v,unitAttackRange(v)+.025)).sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x))[0];
      if(e){const hp=u.hp,enemyHP=e.hp;af327DealDamage(u,e.atk,{source:e,team:e.team,kind:'hit'});c.special.counterTriggered=true;c.special.counterDamage=enemyHP-e.hp;c.special.incomingDamage=hp-u.hp;c.special.incomingRaw=e.atk;}
    }
    if(c.id==='afn_sedef_pervane'&&(u._af285FanUntil||0)>elapsed&&!c.special.projectileTriggered){
      const e=units.find(v=>v.team!==u.team&&af323IsShooter(v));
      if(e){attack(e,u);c.special.projectileTriggered=true;}
    }
    af323UpdateShots();
    const phase=u._af285S||0;
    if(phase!==old)c.phases.push({t:elapsed,phase,target:u._af285C?.t?.heroType||null,targetTeam:u._af285C?.t?.team||null,targetLane:u._af285C?.t?.lane??null});
    return {phase,old,cast:c.stats.cast||0,death:c.special.deathTriggered||false,time:elapsed,fx:c.fx.length,damage:c.damage.length};
  }
  function idIsDeath(id){return id==='af37_iskelet_savasci';}
  function render(){draw(.016);}
  function result(){
    const c=current,u=c.actor;const def=af285Def(u);
    const after=units.map(snapshot);
    if(c.id==='afn_kapi_ustasi')c.special.portalAfter=af285Portal(u).hp;
    const casts=c.stats.cast||0;
    // The cast counter alone is not effect verification (some effects are delayed).
    const evidence=c.damage.some(x=>x.source===c.id&&x.dealt>0)||c.stats.effect>0||c.special.portalAfter>c.special.portalBefore||
      after.some(v=>{const before=c.before.find(b=>b.uid===v.uid);return !before?v.summon:JSON.stringify(v.flags)!==JSON.stringify(before.flags)||v.hp!==before.hp||v.shield!==before.shield||v.x!==before.x||v.dots.length!==before.dots.length;});
    if(!casts&&!idIsDeath(c.id))c.issues.push('NO_CAST_IN_FIXTURE');
    if(!evidence)c.issues.push('NO_OBSERVED_EFFECT');
    if(c.id==='af37_samuray'&&(!c.special.counterTriggered||!(c.special.counterDamage>0)||!(c.special.incomingDamage<c.special.incomingRaw)))c.issues.push('COUNTER_EFFECT_NOT_PROVEN');
    if(c.id==='afn_sedef_pervane'&&(!c.special.projectileTriggered||!(c.stats.deflected>0)))c.issues.push('DEFLECTION_NOT_PROVEN');
    if(c.id==='afn_kapi_ustasi'&&!(c.special.portalAfter>c.special.portalBefore))c.issues.push('PORTAL_REPAIR_NOT_PROVEN');
    if(['afn_sicrayan_kocbasi','afn_bulut_dalgici','afn_alize_bicakli','afn_toprak_yarici','af37_golge_suikastci'].includes(c.id)){
      const before=c.before.find(v=>v.uid===u.uid),actual=after.find(v=>v.uid===u.uid);
      if(!before||!actual||Math.abs(actual.x-before.x)<.001||!(c.stats.damage>0))c.issues.push('SPECIAL_TRAVEL_OR_DAMAGE_NOT_PROVEN');
    }
    // A non-empty effect signal is preliminary, not proof of every effect coefficient or targeting rule.
    if(!c.fx.length&&!idIsDeath(c.id))c.issues.push('NO_ABILITY_VISUAL_EVENT');
    if(c.phases.some(p=>p.targetLane!=null&&p.targetLane!==c.lane))c.issues.push('CROSS_LANE_TARGET_REVIEW');
    if(idIsDeath(c.id)&&(!c.special.deathIdempotent||!c.damage.some(d=>d.source===c.id&&d.dealt>0)))c.issues.push('DEATH_EFFECT_NOT_PROVEN');
    const output={id:c.id,ability:c.ability,description:c.description,groupSize:c.groupSize,side:c.side,lane:c.lane,cd:c.cd,first:c.first,plans:c.plans,stats:c.stats,fx:c.fx,damage:c.damage,phases:c.phases,before:c.before,after,special:c.special,issues:c.issues};
    current=null;units=[];af285ResetBattleEffects();playing=false;
    return output;
  }
  return {roster:()=>roster.map(id=>({id,name:HERO_INFO[id].name,ability:AF285_DEFS[id]?.name,group:AF285_DEFS[id]?.group,description:AF285_DEFS[id]?.desc})),
    begin(){window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__afVsPass=false;}if(af316Raf)cancelAnimationFrame(af316Raf);},
    groupSetup(team,lane){
      window.__afSeed=0x310001;this.begin();af285ResetBattleEffects();elapsed=10;enemyClock=0;eventClock=0;af330State=0x310001;
      const type='af37_kilicli_asker';
      units=[];const target=make('af37_agir_zirhli','enemy',.65,lane,900);
      target.speed=0;target.cd=1e6;target._af285R=Infinity;target.hp=target.maxHp=10000;units.push(target);
      const id=Object.keys(battleCardMap).map(Number).find(id=>battleCardMap[id]?.type===type);
      if(!id||!isUnlocked(type))throw Error('M01 missing from existing guest battle deck');
      if(!battleHandSlots.includes(id)){
        const j=battleDeckQueue.indexOf(id);if(j<0)throw Error('M01 missing from draw queue');
        const previous=battleHandSlots[0];battleHandSlots[0]=id;battleDeckQueue[j]=previous;
      }
      renderBattleRoster();updateHUD();
      last=performance.now();lastPresentedFrame=last;
      const cv=$('game')||document.querySelector('canvas'),r=cv.getBoundingClientRect(),x=laneX(.22);
      return {id,cost:af334CardCost(type,'ally'),gold,position:{x:r.left+x*r.width/W,y:r.top+laneY(lane,x)*r.height/H-6}};
    },
    dragPreview(){
      const d=afBattleDragState;if(!d)return {active:false};
      const g=afBattleResolveGhostPlacement(d);
      draw(.016);
      return {active:true,moved:d.moved,valid:g?.valid,count:g?.xs?.length||0};
    },
    dragResult(lane){
      const squad=units.filter(u=>u.team==='ally'&&u.heroType==='af37_kilicli_asker'),target=units.find(u=>u.uid===900);
      const stats=heroStats('af37_kilicli_asker');
      groupAudit={squad,target,team:'ally',lane,stats:{},initial:squad.map(snapshot),initialStats:{hp:stats.hp,atk:stats.atk},fx:[],frames:0,errorsBefore:window.__arenaForgeTickErrors||0,movement:Object.fromEntries(['ordinary','portalHold','portalExit'].map(name=>[name,{calls:0,opposed:0,crossings:[]}]))};
      last=performance.now();lastPresentedFrame=last;
      return {gold,drag:!!afBattleDragState,hand:battleHandSlots.slice(),count:squad.length,initial:groupAudit.initial,initialStats:groupAudit.initialStats};
    },
    groupAdvance(){
      const g=groupAudit;
      if(af316Raf)cancelAnimationFrame(af316Raf);
      enemyClock=0;tick(last+40);if(af316Raf)cancelAnimationFrame(af316Raf);
      g.frames++;
      const fx=af285Fx.filter(f=>f.card==='af37_kilicli_asker'&&f.team===g.team&&f.k==='af310_m01_cut');
      for(const f of fx)if(!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,t:f.t0,a:f.a,x:f.x0});
      return {time:elapsed,frames:g.frames,targetHP:g.target.hp,fx:g.fx.length,units:g.squad.map(u=>({x:u.x,hp:u.hp,atk:u.atk,tau:u._af321?.tau??null,rig:!!u._af321?.K,vis:u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null,phase:u._af285S||0}))};
    },
    groupResult(){
      const g=groupAudit,result={team:g.team,lane:g.lane,initial:g.initial,initialStats:g.initialStats,stats:g.stats,fx:g.fx,frames:g.frames,targetHP:g.target.hp,labelDraws:g.labelDraws||[],movement:g.movement,errors:(window.__arenaForgeTickErrors||0)-g.errorsBefore};groupAudit=null;playing=false;return result;
    },
    setup,step,render,result,poseEvidence(){return units.filter(u=>u.team===current.side&&u.heroType===current.id).map(u=>({uid:u.uid,x:u.x,hp:u.hp,assistAt:u._af310M01AssistAt??null,tau:u._af321?.tau??null,rig:!!u._af321?.K}));},sceneReady(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;}};
})();
`;
const html=base.replace(marker,probe+marker);
async function main(){
 const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'});res.end(html);});
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 let browser;
 try{
  browser=await chromium.launch({args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:800,height:360}});
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));page.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text());});
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310AbilityAudit,{},{timeout:60000});
  const guest=page.locator('button[data-act="guest"]');
  await guest.first().waitFor({state:'visible',timeout:30000});
  await guest.first().click();
  await guest.first().waitFor({state:'hidden',timeout:30000});
  await page.evaluate(()=>window.af310AbilityAudit.begin());
  await page.waitForFunction(()=>!Array.from(document.querySelectorAll('button[data-act="guest"]')).some(e=>e.getBoundingClientRect().width>0&&getComputedStyle(e).visibility!=='hidden'),{},{timeout:30000});
  // drawBackground deliberately returns before artwork loads. Require a real cached arena frame.
  await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:45000});
  const roster=await page.evaluate(()=>window.af310AbilityAudit.roster());
  assert.equal(roster.length,59);assert.equal(new Set(roster.map(r=>r.id)).size,59);
  assert.ok(roster.every(r=>r.ability&&r.description));
  const priority=['afn_sicrayan_kocbasi','afn_bulut_dalgici','afn_alize_bicakli','afn_toprak_yarici','af37_golge_suikastci'];
  const ordered=[...priority.map(id=>roster.find(r=>r.id===id)),...roster.filter(r=>!priority.includes(r.id))];
  const batches=[ordered.slice(0,3),ordered.slice(3,5)];
  for(let i=5;i<ordered.length;i+=3)batches.push(ordered.slice(i,i+3));
  writeFileSync(path.join(out,'roster-and-batches.json'),JSON.stringify(batches,null,2));
  const cases=[];
  const cdp=await page.context().newCDPSession(page);
  const touch=(type,points)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:points});
  for(const width of [800,740]){
    await page.setViewportSize({width,height:360});
    for(const lane of [0,1,2]){
      const label=width+'-'+lane;
      const init=await page.evaluate(lane=>window.af310AbilityAudit.groupSetup('ally',lane),lane);
      await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:45000});
      const card=page.locator('#battleRoster .battlePick[data-hero-type="af37_kilicli_asker"]').first();
      await card.waitFor({state:'visible'});const r=await card.boundingBox();
      const from={x:r.x+r.width/2,y:r.y+r.height/2};
      await touch('touchStart',[{...from,id:1}]);
      for(let j=1;j<=8;j++)await touch('touchMove',[{x:from.x+(init.position.x-from.x)*j/8,y:from.y+(init.position.y-from.y)*j/8,id:1}]);
      const preview=await page.evaluate(()=>window.af310AbilityAudit.dragPreview());
      assert.ok(preview.active&&preview.moved&&preview.valid&&preview.count===2,'M01 real drag preview invalid: '+JSON.stringify(preview));
      await page.screenshot({path:path.join(out,label+'-ghost.png')});
      await touch('touchEnd',[]);
      const played=await page.evaluate(lane=>window.af310AbilityAudit.dragResult(lane),lane);
      assert.equal(played.count,2);assert.equal(played.drag,false);assert.equal(played.gold,init.gold-init.cost);assert.ok(!played.hand.includes(init.id));
      await page.screenshot({path:path.join(out,label+'-played.png')});
      const trace=[];let priorFx=0,after=0;
      for(let i=0;i<320;i++){
        const v=await page.evaluate(()=>window.af310AbilityAudit.groupAdvance());trace.push(v);
        // 25 simulation samples/sec during first paired strike. Use JPEG for compact evidence.
        if(width===800&&lane===1&&i>=100&&i<150)await page.screenshot({path:path.join(out,'motion-'+String(i).padStart(3,'0')+'.jpg'),type:'jpeg',quality:80});
        if(i===0||i%40===0||v.fx!==priorFx)await page.screenshot({path:path.join(out,label+'-'+String(i).padStart(3,'0')+'.png')});
        priorFx=v.fx;if(v.fx>=2&&++after>=18)break;
      }
      const result=await page.evaluate(()=>window.af310AbilityAudit.groupResult());
      assert.ok(result.fx.some(f=>f.a===0)&&result.fx.some(f=>f.a===1));
      assert.ok(result.targetHP<10000);assert.equal(result.errors,0);
      for(const m of Object.values(result.movement))assert.equal(m.crossings.length,0);
      const rows=result.labelDraws;
      assert.equal(10000-result.targetHP,38,'seeded real attack damage changed');
      if(process.env.AFP_M01_CLEAR_LABEL==='1'){
        if(lane!==0)assert.ok(rows.length>0,'M01 wind-up label missing');
        assert.ok(rows.every(r=>r.age<.30&&r.clearance>=2.9&&r.top>=54),'label obstructs a character or HUD '+JSON.stringify(rows));
      }
      const stat={label,preview,played,damage:10000-result.targetHP,fx:result.fx,frames:result.frames,labelDraws:rows};
      cases.push({stat,trace});writeFileSync(path.join(out,'m01-drag-results.json'),JSON.stringify(cases,null,2));console.log('M01 drag '+JSON.stringify(stat));
    }
  }
  assert.equal(cases.length,6);assert.deepEqual(errors,[]);
  if(process.env.AFP_M01_CLEAR_LABEL!=='1')assert.ok(cases.some(c=>c.stat.labelDraws.some(r=>r.age>=.30)),'old long label was not reproduced');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
