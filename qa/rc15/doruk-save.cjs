'use strict';
// Claude 14.12.2026 · Doruk save acceptance: qa/rc15/nine.cjs + FAILSAVE=1 (every save during tower match-end fails) + stored record
// and two cold reopens. usage: [FAILSAVE=1|MAXCARDS=-1] B=chromium node qa/rc15/doruk-save.cjs HTML OUT tower:51150
// RC1.5 copy of qa/final-regression/replay-batch.cjs (+MAXCARDS loss runs). Engine-real matches, network blocked, no outcome overrides.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,rootOut,...keys]=process.argv.slice(2),width=+(process.env.WIDTH||800),low=process.env.LOW==='1',seed=+(process.env.SEED||31059);
fs.mkdirSync(rootOut,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.nineQA=(()=>{
 const MAXC=+(window.__nineMaxCards||1e9),NOSPELL=!!window.__nineNoSpell;
 let render=true,plan='',tally=[],moves=[],trans=[],labels=[],startRec=null,setupRec=null,runId=0,arm=null,steps=0;
 const originalDraw=draw, originalEnd=endGame, originalCommand=af330Command;
 let botActions=[];
 af330Command=function(cmd){
  const before=enemyEnergy,owned=!!af329?.hand?.some(c=>c.id===cmd.cardId);
  const r=originalCommand.call(this,cmd);
  if(cmd?.side==='enemy'&&botActions.length<400)botActions.push({t:elapsed,type:cmd.type,choice:cmd.mode,slot:cmd.slot,lane:cmd.lane,owned,ok:r.ok,before,after:enemyEnergy,reason:r.msg||null});
  return r;
 };
 draw=function(...a){if(render)return originalDraw(...a);};
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const val=v=>+v||0;
 const pick=(o,k)=>Object.fromEntries(k.map(n=>[n,typeof o?.[n]==='string'?o[n]:val(o?.[n])]));
 const items=()=>({profile:pick(profile,['trophies','wins','losses','credits','bestFloor','towerFloor']),campaign:pick(profile.afpCampaignBattle,['level','highest','wins','losses']),colossus:pick(profile.afpColossusRaid,['level','highest','wins','losses']),sky:pick(profile.af36Sky,['level','highest','wins','losses']),flag:pick(profile.af36Flag,['matches','wins','losses','draws','best']),secret:pick(profile.af35Secret,['stage','clears','darkWins']),echoKeys:Object.keys(profile).filter(k=>/af20[35]|echo/i.test(k)).sort().map(k=>[k,typeof profile[k]==='object'?JSON.stringify(profile[k]).slice(0,1600):profile[k]]),chests:(profile.battleChests||[]).filter(Boolean).length});
 const snap=()=>({mode:gameMode,kind:af35MatchKind,playing,paused:battlePaused,time:+elapsed.toFixed(3),ally:+allySharedHP.toFixed(3),enemy:+enemySharedHP.toFixed(3),units:units.filter(u=>u.hp>0).length,actors:units.filter(u=>u.hp>0&&!u.isBarrier).map(u=>[u.team,u.lane,+u.x.toFixed(4),u.heroType||u.enemyType||'',+(u.hitFlash||0).toFixed(3)]),
 bossDue:af36BossPending(),
 graves:fallenUnits.filter(x=>x.grave).length,
 bosses:units.filter(u=>u.hp>0&&(u.isBoss||u._af205Boss||u._afpColossus||/coloss|golem_boss/i.test(u.heroType||u.enemyType||''))).map(u=>[u._afpBossArtKey||u.heroType||u.enemyType||u.type||'',+u.hp,u.lane]),flag:af36Run.flags?JSON.parse(JSON.stringify(af36Run.flags)):null,wave:gameMode==='echo'&&af203Run?{n:af203Run.wave,waiting:!!af203Run.waiting,active:!!af203Run.active}:null,errors:window.__arenaForgeTickErrors||0});
 const doruk=()=>({floor:profile.towerFloor,best:profile.bestFloor,credits:profile.credits,tower:JSON.stringify(profile.afpModeRewards?.tower??null),seals:JSON.stringify(profile.af328Seals??profile.af328?.seals??null),pending:JSON.stringify(typeof af328Pending!=='undefined'?af328Pending:null)});
 window.__doruk=[];
 window.__nineEnd=function(){return endGame.apply(this,arguments)};
 endGame=function(v,why,opt){
  const active=playing,pre=active?snap():null;
  const b=doruk();const fail=window.__FAILSAVE&&active&&gameMode==='tower';let saves=0;const o=saveProfile;
  if(fail)saveProfile=function(){saves++;return false};
  let r;try{r=originalEnd.apply(this,arguments);}finally{if(fail)saveProfile=o;}
  if(active)window.__doruk.push({fail,saves,before:b,after:doruk(),endText:document.getElementById('endText')?.textContent||'',rewardLine:document.getElementById('rewardLine')?.textContent||''});
  if(active&&!playing)tally.push({result:v,why:String(why??''),title:opt?.title??null,snap:pre,after:items()});
  return r;
 };
 const roster=['af37_agir_zirhli','af37_kizil_duellocu','af37_arbaletci','af37_kilicli_asker','af37_savasci_mizrakci','af37_dovus_ustasi','af37_isik_okcusu','af37_buz_sovalyesi','af37_buz_muhafizi','af37_okcu','af37_kocbasi','af37_alev_muhafizi','af37_orman_okcu','af37_mizrak_ustasi','af37_golge_avcisi','af37_kesifci','af37_savasci'];
 const statsType=t=>HERO_INFO[t]&&isUnlocked(t);
 const command=(o)=>af330Command({...o,side:'ally',commandId:'nine-'+(++runId)});
 const spell=()=>{
  const a=af327S?.abil?.[0];if(!a||a.cd>0)return;
  const active=units.filter(u=>u.team==='enemy'&&u.hp>0&&!u.isBarrier);
  const lane=[0,1,2].sort((x,y)=>active.filter(u=>u.lane===y).length-active.filter(u=>u.lane===x).length)[0]??1;
  const pos=active.find(u=>u.lane===lane)?.x??.5;
  const r=command({type:'castAbility',slot:0,lane,x:pos});if(r.ok)moves.push({at:+elapsed.toFixed(2),spell:a.sp.id,lane});
 };
 function play(){
  const lanes=plan==='flag'?[0,2,1]:plan==='boss'?[1,0,2]:plan==='echo'?[0,1,2]:[1,0,2];
  const load=(l,team)=>units.filter(u=>u.hp>0&&u.lane===l&&u.team===team&&!u.isBarrier).reduce((a,u)=>a+Math.min(7,u.hp/90),0);
  const lowest=lanes.slice().sort((x,y)=>(load(x,'ally')-.38*load(x,'enemy'))-(load(y,'ally')-.38*load(y,'enemy')));
  const side=plan==='flag'||plan==='echo'?lowest:lanes.slice();
  const cards=battleHandSlots.map(id=>({id,t:battleCardMap[id]?.type})).filter(a=>a.t&&af334CardCost(a.t,'ally')<=gold+.00001);
  for(const c of cards)for(const l of side){
   const r=command({type:'playCard',cardId:c.id,lane:l,x:.46});
   if(r.ok){moves.push({at:+elapsed.toFixed(2),type:c.t,lane:l,cost:r.cost??null});return;}
  }
 }
 return {
  launch(mode,seed,level){
   plan=mode;tally=[];moves=[];trans=[];labels=[];setupRec=null;runId=0;steps=0;arm=null;render=true;
   window.__afSeed=seed;let roll=seed;Math.random=()=>{roll=(Math.imul(roll,1664525)+1013904223)>>>0;return roll/4294967296;};
   window.__AFPOnlineContext=null;window.__AF321_FORCE_2D=true;botActions=[];window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   profile.unlocked=profile.unlocked||{};profile.heroLevels=profile.heroLevels||{};
   for(const t of PREP_HERO_TYPES){profile.unlocked[t]=true;profile.heroLevels[t]=level;}
   preparedDeckTypes=[...new Set([...roster.filter(statsType),...PREP_HERO_TYPES.filter(statsType)])].slice(0,12);
   if(window.AFPDifficulty)window.AFPDifficulty.set('normal');
   if(mode==='dark'||mode==='secret'){
    const lock0=window.AFPDarkPass.status();profile.trophies=400;profile.bestFloor=mode==='secret'?10:5;profile.wins=5;
    let d=window.AFPDarkPass.unlock();
    if(mode==='secret'){profile.af35Secret={...(profile.af35Secret||{}),darkWins:3};setupRec={lock0,d,s:window.AFPSecret.unlock()};}
    else setupRec={lock0,d};
   }
   startRec=items();
   let result;
   if(mode==='arena'){window.__AFPDisguisedArena=true;result=window.AFPOnlineBattleInternal.startDisguisedArena();}
   else if(mode==='flag'||mode==='sky'){if(mode==='sky')af36Sky().level=5;result=af36Start(mode);}
   else if(mode==='tower'){profile.towerFloor=5;result=startTowerFromHub();}
   else if(mode==='echo')result=window.__AFP171Bridge.startEcho();
   else if(mode==='boss')result=afpLaunchColossusBattleV36074();
   else if(mode==='campaign'){afpCampaignBattleState().level=10;window.__afpStoryPass=true;try{result=afpLaunchPve('campaign');}finally{window.__afpStoryPass=false;}}
   else if(mode==='dark')result=window.AFPDarkPass.start();
   else if(mode==='secret')result=window.AFPSecret.start();
   stop();return {result,deck:preparedDeckTypes.slice(),setupRec};
  },
  auditFair(){
   if(!afHeroicFairBot()||!af329)return null;
   const old=preparedDeckTypes,card=af329.hand[0];
   const deckA=af329BuildDeck(af329Rng(977));let deckB;
   try{preparedDeckTypes=PREP_HERO_TYPES.filter(t=>!old.includes(t)).slice(-12);deckB=af329BuildDeck(af329Rng(977));}finally{preparedDeckTypes=old;}
   const v=af329View(),prior=enemyEnergy;
   enemyEnergy=0;
   const deny=AFP_LocalMatchAdapter.send({side:'enemy',type:'playCard',cardId:card.id,lane:1,x:.76});
   enemyEnergy=prior;
   const denyBad=AFP_LocalMatchAdapter.send({side:'enemy',type:'playCard',cardId:'no-such-card',lane:1,x:.76});
   const rejectInvisible=af281CanPickUnit({_afp177CaptiveBy:{},hp:100,team:'ally'});
   const fakeView={...v,me:{...v.me,energy:6,cap:6,hand:v.me.hand.map(c=>({...c,cost:Math.min(c.cost,6)}))},units:[{team:'foe',lane:2,x:.91,hp:60,maxHp:60,atk:9,type:'warrior',role:'warrior'}]};
   const decision=af329Decide(fakeView);
   return {deckA,deckB,hand:v.me.hand.length,foeKeys:Object.keys(v.foe),deny,denyBad,rejectInvisible,decision,label:$('enemyPlayerName')?.textContent};
  },
  begin(){
   stop();render=true;draw(.016);stop();last=performance.now();lastPresentedFrame=last;
   return {snap:snap(),startRec,setupRec,ready:!!window.__AFPBattleSceneFrameReady,deck:preparedDeckTypes.slice(),w:W,h:H,low:LOW_POWER_DEVICE};
  },
  next(n){
   for(let j=0;j<n&&playing;j++,steps++){
    if(gameMode==='echo'&&af203Run?.waiting)break;
    if(battlePaused)break;
    if(!arm&&plan==='echo')arm={i:0};
    if(steps%5===0&&moves.filter(m=>m.type).length<MAXC){if(steps%20===0&&!NOSPELL)spell();play();}
    render=false;tick(last+40);stop();
    if(steps%24===0)labels.push({time:+elapsed.toFixed(2),mode:gameMode,alive:units.filter(x=>x.hp>0).length});
   }
   render=true;if(playing)draw(.016);stop();return snap();
  },
  auditText(){
   const words=(count,atX,atY)=>Array.from({length:count},(_,i)=>({x:atX+i%3*4,y:atY+(i%6)*3,sourceX:atX+i%3*4,sourceY:atY+(i%6)*3,text:i%6===0?'+24':'-'+(51+i),color:'#ffc66c',life:.50,max:.68}));
   const paint=items=>{
    const prior=combatTexts,original=ctx.fillText,record=[];
    try{
      combatTexts=items;
      ctx.fillText=function(txt,...rest){record.push([String(txt),...rest.slice(0,2)]);return original.call(this,txt,...rest);};
      drawCombatTexts(.02);
      return {numbers:record.filter(x=>(x[0].startsWith('+')||x[0].startsWith('-'))&&Number.isFinite(+x[0])).length,text:record.map(x=>x[0]),events:combatTexts.length};
    }finally{ctx.fillText=original;combatTexts=prior;}
   };
   const calm=paint(words(3,W*.5,H*.46));
   const busy=paint([...words(8,W*.77,H*.44),...words(8,W*.37,H*.42),{x:W*.77,y:H*.47,text:'MUHAFIZ',color:'#fff',life:.52,max:.68}]);
   return {calm,busy};
  },
  sample:snap,
  ready(){draw(0);return !!(playing&&window.__AFPBattleSceneFrameReady);},
  rearm(){stop();last=performance.now();lastPresentedFrame=last;return snap();},
  results(){return {af36Status:window.AFP36&&window.AFP36.status?JSON.parse(JSON.stringify(window.AFP36.status())):null,skyProfile:profile.af36Sky?JSON.parse(JSON.stringify(profile.af36Sky)):null,tally,moves,trans,labels,botActions,summary:snap(),startRec,after:items(),setupRec,
    resultText:Array.from(document.querySelectorAll('#result, #resultTitle, #resultText, #resultBox, #gameOver, #resultScreen')).filter(x=>!x.hidden&&x.getBoundingClientRect().width>0).map(x=>[x.id,x.innerText.slice(0,450)])};}
 };
})();
`;
async function main(){
 const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('bridge anchor');const page=src.replace(marker,probe+marker);
 const sha=crypto.createHash('sha256').update(src).digest('hex');
 const server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{for(const key of keys){
  const [mode,seedStr,lvStr]=key.split(':');
  const out=path.join(rootOut,seedStr||''),matchSeed=+(seedStr||seed),level=+(lvStr||process.env.LEVEL||20);
  fs.mkdirSync(out,{recursive:true});
  const p=await b.newPage({viewport:{width,height:360}}),errors=[],outgoing=[],trace=[];
  p.on('pageerror',e=>errors.push(String(e)));p.setDefaultTimeout(45000);
  await p.addInitScript(([m,ns])=>{window.__nineMaxCards=m;window.__nineNoSpell=ns;},[process.env.MAXCARDS||'',process.env.MAXCARDS?1:0]);
  await p.addInitScript(f=>{window.__FAILSAVE=f},process.env.FAILSAVE==='1');
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>{outgoing.push(new URL(r.request().url()).hostname);return r.abort();});
  if(p.routeWebSocket)await p.routeWebSocket(/.*/,w=>w.close());
  let data;
  try{
   await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.nineQA);
   const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
   const l=await p.evaluate(([mode,seed,l])=>nineQA.launch(mode,seed,l),[mode,matchSeed,level]);
   await p.waitForFunction(()=>nineQA.ready());
   const initial=await p.evaluate(()=>nineQA.begin()); const qa=await p.evaluate(()=>nineQA.auditText()); console.log('TEXT-QA',mode,JSON.stringify(qa));const dir=path.join(out,mode);fs.mkdirSync(dir,{recursive:true});
   const grab=()=>process.env.CAPTURE==='0'?Buffer.alloc(0):p.screenshot({type:'jpeg',quality:72,timeout:30000});
   const opening=[{state:initial.snap,frame:await grab()}], combat=[], ring=[], early=[];
   let at=initial.snap, peak=null, seq=0;
   const wantedBoss=['boss','echo','tower','campaign','sky','dark'].includes(mode);
   for(let k=0;k<1600;k++){
    const captureOpening=opening.length<9;
    const captureFight=!!peak&&combat.length<28;
    const toCapture=captureOpening||captureFight;
    at=await p.evaluate(n=>nineQA.next(n),toCapture?3: peak||!wantedBoss?16:10);trace.push(at);
    if(!at.playing){break;}
    if(at.wave?.waiting){
     const next=p.locator('[data-echo-next]').first();
     await next.waitFor({state:'visible'});await next.click();await next.waitFor({state:'hidden'});
     at=await p.evaluate(()=>nineQA.rearm());trace.push(at);
    }
    if(at.paused&&!at.wave?.waiting)break;
    if(captureOpening){opening.push({state:at,frame:await grab()});continue;}
    if(captureFight){combat.push({state:at,frame:await grab()});continue;}
    const hits=at.actors.some(a=>a[4]>.035);
    // Record a sparse backup of the first actual exchange; boss chapter gets priority.
    if(!peak&&hits&&early.length<11)early.push({state:at,frame:await grab()});
    const chosen=wantedBoss?at.bosses.length>0:(at.graves>0||hits&&at.time>=4&&at.units>=4);
    if(!peak&&chosen){
      peak={t:at.time,bosses:at.bosses};
      if(!wantedBoss)combat.push(...early.slice(-4));
      combat.push({state:at,frame:await grab()});
      console.log('CAPTURE',mode,JSON.stringify(peak));
    }
   }
   if(!combat.length)combat.push(...early);
   if(!combat.length&&opening.length)combat.push(opening.at(-1));
   await p.waitForTimeout(260);
   const ending={state:at,frame:await grab()};
   data=await p.evaluate(()=>nineQA.results());Object.assign(data,{qa,initial,launch:l,trace,errors,sha,mode,width,low,seed:matchSeed,level,outgoing:[...new Set(outgoing)],peak,video:{opening:opening.map(x=>x.state),combat:combat.map(x=>x.state),ending:ending.state}});
   const name=(i)=>String(i).padStart(4,'0')+'.jpg';
   for(const [kind,arr] of [['open',opening],['combat',combat],['end',[ending]]]){
     if(process.env.CAPTURE==='0')continue;
     const dest=path.join(dir,kind);fs.mkdirSync(dest,{recursive:true});
     arr.forEach((o,i)=>fs.writeFileSync(path.join(dest,name(i)),o.frame));
   }
  }catch(e){data={mode,sha,width,low,error:String(e),errors,trace,seed:matchSeed,level};console.error(mode,e.message);}
  fs.writeFileSync(path.join(out,mode+'.json'),JSON.stringify(data,null,2));
  try{console.log('DORUK',mode,JSON.stringify(await p.evaluate(()=>window.__doruk)))}catch(e){console.log('DORUK-ERR',String(e))}
  try{const rd=()=>p.evaluate(()=>{const s=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'{}');return {storedFloor:s.towerFloor,storedTower:s.afpModeRewards?.tower?.tokens??null,storedCredits:s.credits,live:typeof profile!=='undefined'?{floor:profile.towerFloor,tower:profile.afpModeRewards?.tower?.tokens??null,credits:profile.credits}:null}});
   console.log('PERSIST-1',JSON.stringify(await rd()));
   if(process.env.DOUBLE==='1'){ // a second terminal call for the same match must not pay again
    const again=await p.evaluate(()=>{const g=()=>({floor:profile.towerFloor,credits:profile.credits,tower:profile.afpModeRewards?.tower?.tokens??null,seals:JSON.stringify(profile.af328Seals??null)});const b=g();let err=null;try{window.__nineEnd(true)}catch(e){err=String(e)}return {before:b,after:g(),err}});
    console.log('DOUBLE',JSON.stringify(again));
   }
   for(let k=2;k<=3;k++){await p.reload();await p.waitForFunction(()=>typeof profile!=='undefined'&&profile&&'towerFloor' in profile,null,{timeout:60000});console.log('PERSIST-'+k,JSON.stringify(await rd()));}
  }catch(e){console.log('PERSIST-ERR',String(e).slice(0,200))}
  console.log(mode,JSON.stringify({status:data.error?'error':data.tally?.length===1&&!data.errors?.length&&!data.summary?.errors?'terminal':'open',t:data.summary?.time,r:data.tally?.[0]?.result,why:data.tally?.[0]?.why,cards:data.moves?.filter(x=>x.type).length,spells:data.moves?.filter(x=>x.spell).length,kind:data.initial?.snap?.kind,flag:data.tally?.[0]?.snap?.flag?.score,waves:data.trans?.length,e:data.errors?.length}));
  await p.close();
 }}finally{await b.close();server.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1});

