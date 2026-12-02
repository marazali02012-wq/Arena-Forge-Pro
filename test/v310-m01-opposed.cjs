'use strict';
// 310-01 ability preservation audit: controlled 2v2/3v3 fixtures in the actual
// game's ability scheduler. No direct def.impact invocation or production change.
// These are not full matches; group interactions, card text and rendering need review.
const assert=require('node:assert/strict');
const {createServer}=require('node:http');
const {readFileSync,writeFileSync,mkdirSync}=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const out=process.argv[2]||'m01-opposed-evidence';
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

  const originalStat=af285Stat;
  af285Stat=function(type,key,n){if(current&&current.id===type)current.stats[key]=(current.stats[key]||0)+(n==null?1:n);if(groupAudit){const row=groupAudit.stats[type]||(groupAudit.stats[type]={});row[key]=(row[key]||0)+(n==null?1:n);}return originalStat.apply(this,arguments);};
  const originalEmit=af285Emit;
  af285Emit=function(k,u,o){const result=originalEmit.apply(this,arguments);if(current&&u===current.actor&&current.fx.length<100)current.fx.push({t:elapsed,k,detail:o?.a});return result;};
  // Fixture-only HP write ledger. Some normal attacks and heals bypass DealDamage.
  function observeFixtureHp(g,unit,key){
    const d=Object.getOwnPropertyDescriptor(unit,'hp');
    if(!d||!Object.prototype.hasOwnProperty.call(d,'value')||!d.configurable||!d.writable)throw Error('unexpected fixture HP descriptor');
    let hp=d.value;
    Object.defineProperty(unit,'hp',{enumerable:d.enumerable,configurable:true,get(){return hp;},set(next){
      const before=hp;hp=next;
      if(!Object.is(before,next))g.hpWrites.push({key,frame:g.frames,inTick:g.diagInTick,t:elapsed,before,after:next,
        allyHero:af332B?.ally?.hero??null,enemyHero:af332B?.enemy?.hero??null,
        stack:String(new Error().stack||'').split('\\n').slice(1,9)});
    }});
    g.restoreHp.push(()=>Object.defineProperty(unit,'hp',{...d,value:hp}));
  }
  const originalDamage=af327DealDamage;
  af327DealDamage=function(v,amount,o){const before=v?.hp;const g=groupAudit;const seq=g?g.diagSeq++:null;const d=originalDamage.apply(this,arguments);if(g)g.diagEvents.push({seq,frame:g.frames,inTick:g.diagInTick,t:elapsed,source:o?.source?.uid??null,target:v?.uid??null,kind:o?.kind??null,amount,before,after:v?.hp,dealt:d});if(current&&(o?.source?.heroType===current.id||v===current.actor||o?.source?._af285SummonBy===current.actor))current.damage.push({t:elapsed,source:o?.source?.heroType,target:v?.heroType,team:v?.team,kind:o?.kind,before,after:v?.hp,dealt:d});return d;};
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
    duelSetup(lane){
      // Isolate platform parity: keep the real hero passives, but select identical opponents.
      // af327StartBattle consumes af332PendingEnemy via the game's existing VS path.
      // The artwork warm-up calls begin() before the first fixture. startGame()
      // deliberately returns when playing is already true. Stop only that offline
      // QA battle, without recording a result, before entering the real start path.
      if(groupAudit)throw Error('previous duel fixture not closed');
      if(af316Raf)cancelAnimationFrame(af316Raf);
      if(window.__AFPOnlineContext?.active)throw Error('refusing to reset an online battle');
      playing=false;
      const pendingBefore=af332PendingEnemy;
      const expectedEnemy='noella';
      window.__afSeed=0x310001;
      af332PendingEnemy=expectedEnemy;
      try{this.begin();}finally{af332PendingEnemy=null;}
      if(af332B?.ally?.hero!=='ruul'||af332B?.enemy?.hero!==expectedEnemy||
         af332B?.ally?.lv!==1||af332B?.enemy?.lv!==1){
        throw Error('platform fixture hero context mismatch: '+JSON.stringify({ally:af332B?.ally?.hero,enemy:af332B?.enemy?.hero,allyLevel:af332B?.ally?.lv,enemyLevel:af332B?.enemy?.lv}));
      }
      af285ResetBattleEffects();elapsed=10;enemyClock=0;eventClock=0;af330State=0x310001;
      units=[];fallenUnits=[];const type='af37_kilicli_asker',stats=heroStats(type);
      const squads={};
      for(const team of ['ally','enemy']){
        const xs=af214SquadPlacement(type,lane,team==='ally'?.22:.78,team);
        if(!xs||xs.length!==2)throw Error('real opposing squad placement rejected');
        squads[team]=af214SpawnSquad(type,team,lane,xs,stats,stats.level);
      }
      groupAudit={squads,initial:[...units].map(snapshot),stats:{},fx:[],frames:0,diagEvents:[],diagSeq:0,diagInTick:false,hpWrites:[],restoreHp:[],pendingBefore,errorsBefore:window.__arenaForgeTickErrors||0,movement:Object.fromEntries(['ordinary','portalHold','portalExit'].map(name=>[name,{calls:0,opposed:0,crossings:[]}]))};
      for(const [team,squad] of Object.entries(squads))squad.forEach((u,i)=>observeFixtureHp(groupAudit,u,team+':'+i));
      last=performance.now();lastPresentedFrame=last;
      return groupAudit.initial;
    },
    duelStep(){
      const g=groupAudit;if(af316Raf)cancelAnimationFrame(af316Raf);
      // QA only: capture state around the original tick, not a substitute simulation.
      const qaState=()=>({elapsed,last,seed:window.__afSeed??null,gameSeed:af330State,heroContext:{pendingBefore:g.pendingBefore??null,ally:af332B?.ally?.hero??null,enemy:af332B?.enemy?.hero??null,allyLevel:af332B?.ally?.lv??null,enemyLevel:af332B?.enemy?.lv??null},
        squads:Object.fromEntries(Object.entries(g.squads).map(([team,squad])=>[team,squad.map((u,i)=>({key:team+':'+i,hp:u.hp,x:u.x,cd:u.cd,attackPeriod:u.attackPeriod,abilityReady:u._af285R??null,phase:u._af285S||0,hits:u._afp355Hits||0,target:u._afTgt?Object.entries(g.squads).flatMap(([t,s])=>s.map((v,j)=>[v,t+':'+j])).find(([v])=>v===u._afTgt)?.[1]??null:null}))]))});
      const qaBefore=qaState();
      g.diagInTick=true;
      try{enemyClock=0;tick(last+40);}finally{g.diagInTick=false;}
      if(af316Raf)cancelAnimationFrame(af316Raf);
      const qaAfter=qaState();
      g.frames++;
      for(const f of af285Fx.filter(f=>f.card==='af37_kilicli_asker'&&f.k==='af310_m01_cut'))if(!g.fx.some(e=>e.id===f.id))g.fx.push({id:f.id,t:f.t0,a:f.a,team:f.team,lane:f.lane});
      const rows=Object.fromEntries(Object.entries(g.squads).map(([team,squad])=>[team,squad.map(u=>({x:u.x,hp:u.hp,atk:u.atk,alive:units.includes(u)&&u.hp>0,phase:u._af285S||0,rig:!!u._af321?.K,vis:u._vis?{x:u._vis.x,y:u._vis.y}:null}))]));
      return {t:elapsed,fx:g.fx.length,rows,fallen:fallenUnits.filter(f=>f.heroType==='af37_kilicli_asker').length,diag:{before:qaBefore,after:qaAfter,damage:g.diagEvents.splice(0),hpWrites:g.hpWrites.splice(0)}};
    },
    duelResult(){
      const g=groupAudit;const result={initial:g.initial,frames:g.frames,fx:g.fx,movement:g.movement,errors:(window.__arenaForgeTickErrors||0)-g.errorsBefore};for(const restore of g.restoreHp)restore();groupAudit=null;playing=false;return result;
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
  for(const width of [800,740]){
    await page.setViewportSize({width,height:360});
    for(const lane of [0,1,2]){
      const label=width+'-'+lane,initial=await page.evaluate(lane=>window.af310AbilityAudit.duelSetup(lane),lane);
      assert.equal(initial.length,4);
      await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:45000});
      const trace=[];let priorFx=0,priorFallen=0,finishedAt=-1;
      for(let i=0;i<600;i++){
        const v=await page.evaluate(()=>window.af310AbilityAudit.duelStep());trace.push(v);
        if(i===0||i===40||i%100===0||v.fx!==priorFx||v.fallen!==priorFallen||v.diag.hpWrites.some(w=>w.after>w.before))await page.screenshot({path:path.join(out,label+'-'+String(i).padStart(3,'0')+'.jpg'),type:'jpeg',quality:85});
        priorFx=v.fx;priorFallen=v.fallen;
        if(finishedAt<0&&Object.values(v.rows).some(rows=>rows.every(u=>!u.alive)))finishedAt=i;
        if(finishedAt>=0&&i-finishedAt>=30)break;
      }
      const result=await page.evaluate(()=>window.af310AbilityAudit.duelResult());
      const final=trace.at(-1),start=trace[0];
      const moved=Object.fromEntries(['ally','enemy'].map(team=>[team,trace.some(v=>v.rows[team].some((u,i)=>Math.abs(u.x-start.rows[team][i].x)>.05))]));
      const damage=Object.fromEntries(['ally','enemy'].map(team=>[team,Math.max(...trace.map(v=>v.rows[team].reduce((sum,u)=>sum+Math.max(0,56-u.hp),0)))]));
      // Measure actual rendered foot positions for both live members, not simulation x.
      // Baseline six cases: 20.12–21.25px. Candidate target >=24px at H=360.
      const depthGaps=trace.flatMap(v=>Object.values(v.rows).filter(rows=>rows.length===2&&rows.every(u=>u.alive&&u.rig&&u.vis&&Number.isFinite(u.vis.y))).map(rows=>Math.abs(rows[0].vis.y-rows[1].vis.y)));
      assert.ok(depthGaps.length>=100,'insufficient paired render samples: '+label);
      const minDepthGap=Math.min(...depthGaps);
      const stat={minDepthGap,depthSamples:depthGaps.length,label,moved,damage,deathObserved:trace.some(v=>v.fallen>0),elimination:finishedAt>=0,fx:result.fx,frames:trace.length,opposedMoves:Object.values(result.movement).reduce((sum,v)=>sum+v.opposed,0),crossings:Object.values(result.movement).flatMap(v=>v.crossings),errors:result.errors};
      cases.push({stat,trace});writeFileSync(path.join(out,'m01-opposed-results.json'),JSON.stringify(cases,null,2));console.log('M01 opposed '+JSON.stringify(stat));
      assert.ok(minDepthGap>=24,'paired visual depth too narrow: '+label+' '+minDepthGap);
      assert.deepEqual(damage,{ally:100,enemy:112},'fixed-seed baseline damage changed: '+label);
      assert.ok(moved.ally&&moved.enemy,'both teams must actually move');
      assert.ok(damage.ally>0&&damage.enemy>0,'both teams must take damage');
      assert.ok(stat.fx.some(f=>f.a===0)&&stat.fx.some(f=>f.a===1),'paired strike missing');
      assert.ok(stat.deathObserved&&stat.elimination,'real death and group elimination missing');
      assert.ok(stat.opposedMoves>0);assert.equal(stat.crossings.length,0);assert.equal(stat.errors,0);
    }
  }
  assert.equal(cases.length,6);assert.deepEqual(errors,[]);
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
