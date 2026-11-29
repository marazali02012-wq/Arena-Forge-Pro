'use strict';
// 310-01 ability preservation audit: controlled 2v2/3v3 fixtures in the actual
// game's ability scheduler. No direct def.impact invocation or production change.
// These are not full matches; group interactions, card text and rendering need review.
const assert=require('node:assert/strict');
const {createServer}=require('node:http');
const {readFileSync,writeFileSync,mkdirSync}=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const out=process.argv[2]||'v310-ability-evidence';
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
  const originalDamage=af327DealDamage;
  af327DealDamage=function(v,amount,o){const before=v?.hp;const d=originalDamage.apply(this,arguments);if(current&&(o?.source===current.actor||v===current.actor||o?.source?._af285SummonBy===current.actor))current.damage.push({t:elapsed,source:o?.source?.heroType,target:v?.heroType,team:v?.team,kind:o?.kind,before,after:v?.hp,dealt:d});return d;};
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
    return {phase,old,cast:c.stats.cast||0,death:c.special.deathTriggered||false,time:elapsed};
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
    groupSetup(left,right,lane){
      this.begin();af285ResetBattleEffects();elapsed=10;enemyClock=0;eventClock=0;
      const spawnGroup=(ids,team)=>ids.map((id,i)=>make(id,team,(team==='ally'?.34:.66)+(team==='ally'?-1:1)*i*.045,lane,(team==='ally'?100:200)+i));
      units=[...spawnGroup(left,'ally'),...spawnGroup(right,'enemy')];
      groupAudit={left,right,lane,stats:{},movement:Object.fromEntries(['ordinary','portalHold','portalExit'].map(name=>[name,{calls:0,opposed:0,crossings:[]}])),initial:units.map(snapshot),frames:0,ended:false,errorsBefore:window.__arenaForgeTickErrors||0};
      last=performance.now();lastPresentedFrame=last;
      return groupAudit.initial;
    },
    groupAdvance(count){
      for(let i=0;i<count&&playing&&!battlePaused;i++){
        if(af316Raf)cancelAnimationFrame(af316Raf);
        // Keep only these groups on the field. The actual production tick still
        // runs movement, attacks, special abilities, projectile impacts and rendering.
        enemyClock=0;tick(last+100);if(af316Raf)cancelAnimationFrame(af316Raf);
        groupAudit.frames++;
        if(!units.some(u=>u.team==='ally'&&u.hp>0)||!units.some(u=>u.team==='enemy'&&u.hp>0))break;
      }
      groupAudit.ended=!playing||battlePaused||!units.some(u=>u.team==='ally'&&u.hp>0)||!units.some(u=>u.team==='enemy'&&u.hp>0);
      return {ended:groupAudit.ended,frames:groupAudit.frames,time:elapsed,stats:groupAudit.stats};
    },
    groupResult(){
      const g=groupAudit;const result={...g,final:units.map(snapshot),tickErrors:(window.__arenaForgeTickErrors||0)-g.errorsBefore,lastError:window.__arenaForgeLastTickError||null,paused:battlePaused};groupAudit=null;playing=false;return result;
    },
    setup,step,render,result,sceneReady(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;}};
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
  if(process.env.AFP_ACTIVE_GROUPS==='1'){
    const cases=[];
    for(const size of [2,3]){
      const groups=[];
      for(let i=0;i<ordered.length;i+=size){
        const members=ordered.slice(i,i+size).map(r=>r.id);
        for(const entry of ordered){if(members.length===size)break;if(!members.includes(entry.id))members.push(entry.id);}
        groups.push(members);
      }
      for(let i=0;i<groups.length;i++){
        const left=groups[i],right=groups[(i+1)%groups.length],lane=i%3;
        await page.evaluate(({left,right,lane})=>window.af310AbilityAudit.groupSetup(left,right,lane),{left,right,lane});
        await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:45000});
        let signal;
        // Extend all scenarios up to 54 simulated seconds; preserve natural termination.
        const progress=[];
        for(let b=0;b<36;b++){
          signal=await page.evaluate(()=>window.af310AbilityAudit.groupAdvance(15));
          progress.push({frames:signal.frames,time:signal.time,stats:signal.stats,ended:signal.ended});
          if(b===2||b===6||b===11||b===23||signal.ended||b===35)await page.screenshot({path:path.join(out,'group-'+size+'-'+i+'-'+b+'.png'),timeout:15000});
          if(signal.ended)break;
        }
        const row=await page.evaluate(()=>window.af310AbilityAudit.groupResult());
        cases.push({...row,size,index:i,progress});
        writeFileSync(path.join(out,'active-group-results.json'),JSON.stringify(cases,null,2));
        console.log('active group '+size+' '+i+' '+JSON.stringify({frames:row.frames,stats:row.stats,tickErrors:row.tickErrors,lastError:row.lastError,paused:row.paused}));
      }
    }
    const covered=new Set(cases.flatMap(c=>[...c.left,...c.right]));
    const used=new Set(cases.flatMap(c=>Object.keys(c.stats).filter(id=>c.stats[id].cast||c.stats[id].effect)));
    writeFileSync(path.join(out,'active-summary.json'),JSON.stringify({cases:cases.length,covered:[...covered],abilityObserved:[...used],notObserved:[...covered].filter(id=>!used.has(id)),ended:cases.filter(c=>c.ended).length,unfinished:cases.filter(c=>!c.ended).map(c=>({size:c.size,index:c.index,left:c.left,right:c.right,final:c.final,progress:c.progress})),errors},null,2));
    const movement=Object.fromEntries(['ordinary','portalHold','portalExit'].map(name=>[name,{calls:cases.reduce((n,c)=>n+c.movement[name].calls,0),opposed:cases.reduce((n,c)=>n+c.movement[name].opposed,0),crossings:cases.flatMap(c=>c.movement[name].crossings)}]));
    writeFileSync(path.join(out,'movement-summary.json'),JSON.stringify(movement,null,2));
    console.log('all active movement '+JSON.stringify(movement));
    assert.ok(movement.ordinary.opposed>0,'ordinary hostile movement not covered');
    for(const [name,entry] of Object.entries(movement))assert.equal(entry.crossings.length,0,name+' ordinary hostile crossing');
    assert.equal(cases.length,50);assert.equal(covered.size,59);
    assert.ok(cases.every(c=>c.frames>0&&!c.tickErrors&&!c.paused),'battle loop failure');
    assert.deepEqual(errors,[]);
    return;
  }
  const results=[];
  for(let g=0;g<batches.length;g++){
   for(const entry of batches[g])for(const size of [2,3]){
    const options={id:entry.id,size,side:size===2?'ally':'enemy',lane:g%3};
    try{
     await page.evaluate(o=>window.af310AbilityAudit.setup(o.id,o.size,o.side,o.lane),options);
     let captured=false;
     for(let block=0;block<80;block++){
      const signal=await page.evaluate(()=>{
       let x;for(let i=0;i<5;i++){x=window.af310AbilityAudit.step();if(x.phase===2&&x.old!==2||x.death&&x.time<10.8)break;}return x;
      });
      if(!captured&&(signal.phase===2||signal.death)){
       await page.evaluate(()=>window.af310AbilityAudit.render());
       await guest.first().waitFor({state:'hidden',timeout:10000});
       await page.screenshot({path:path.join(out,entry.id+'-'+size+'v'+size+'-cast.png'),timeout:10000});
       captured=true;
      }
      if(signal.time>=17.5)break;
     }
     const row=await page.evaluate(()=>window.af310AbilityAudit.result());
     results.push({...row,batch:g+1,captured});
    }catch(e){results.push({id:entry.id,ability:entry.ability,batch:g+1,groupSize:size,issues:['HARNESS_ERROR'],error:String(e)});}
    writeFileSync(path.join(out,'ability-results.json'),JSON.stringify(results,null,2));
   }
   console.log('batch '+(g+1)+' '+JSON.stringify(results.filter(r=>r.batch===g+1).map(r=>({id:r.id,size:r.groupSize,stats:r.stats,issues:r.issues,error:r.error}))));
  }
  writeFileSync(path.join(out,'summary.json'),JSON.stringify({total:results.length,unique:new Set(results.map(r=>r.id)).size,issues:results.filter(r=>r.issues?.length),errors},null,2));
  assert.equal(results.length,118);assert.equal(new Set(results.map(r=>r.id)).size,59);
  assert.deepEqual(errors,[]);
  assert.equal(results.filter(r=>r.issues?.length).length,0,'ability fixtures requiring investigation (not necessarily engine bugs)');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
