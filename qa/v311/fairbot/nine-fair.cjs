'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,...keys]=process.argv.slice(2),width=+(process.env.WIDTH||800),low=process.env.LOW==='1',seed=+(process.env.SEED||31059);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.nineQA=(()=>{
 let render=true,plan='',tally=[],moves=[],trans=[],labels=[],startRec=null,setupRec=null,runId=0,arm=null;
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
 const snap=()=>({mode:gameMode,kind:af35MatchKind,playing,paused:battlePaused,time:+elapsed.toFixed(3),ally:+allySharedHP.toFixed(3),enemy:+enemySharedHP.toFixed(3),units:units.filter(u=>u.hp>0).length,bosses:units.filter(u=>u.isBoss||u._af205Boss||u._afpColossus||/coloss|golem_boss/i.test(u.heroType||u.enemyType||'')).map(u=>[u.heroType||u.enemyType||u.type||'',+u.hp,u.lane]),flag:af36Run.flags?JSON.parse(JSON.stringify(af36Run.flags)):null,wave:gameMode==='echo'&&af203Run?{n:af203Run.wave,waiting:!!af203Run.waiting,active:!!af203Run.active}:null,errors:window.__arenaForgeTickErrors||0});
 endGame=function(v,why,opt){
  const active=playing,pre=active?snap():null;
  const r=originalEnd.apply(this,arguments);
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
   plan=mode;tally=[];moves=[];trans=[];labels=[];setupRec=null;runId=0;arm=null;render=true;
   let roll=seed;Math.random=()=>{roll=(Math.imul(roll,1664525)+1013904223)>>>0;return roll/4294967296;};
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
   else if(mode==='flag'||mode==='sky')result=af36Start(mode);
   else if(mode==='tower')result=startTowerFromHub();
   else if(mode==='echo')result=window.__AFP171Bridge.startEcho();
   else if(mode==='boss')result=afpLaunchColossusBattleV36074();
   else if(mode==='campaign'){window.__afpStoryPass=true;try{result=afpLaunchPve('campaign');}finally{window.__afpStoryPass=false;}}
   else if(mode==='dark')result=window.AFPDarkPass.start();
   else if(mode==='secret')result=window.AFPSecret.start();
   return {result,deck:preparedDeckTypes.slice(),setupRec};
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
   for(let j=0;j<n&&playing;j++){
    if(gameMode==='echo'&&af203Run?.waiting){
     const before={hp:allySharedHP,wave:af203Run.wave,t:elapsed,units:units.filter(x=>x.team==='ally').length};
     if(!af203ResumeWave())break;
     trans.push({before,after:{hp:allySharedHP,wave:af203Run.wave,units:units.filter(x=>x.team==='ally').length}});stop();last=performance.now();lastPresentedFrame=last;
    }
    if(battlePaused)break;
    if(!arm&&plan==='echo')arm={i:0};
    if(j%5===0){if(j%20===0)spell();play();}
    render=false;tick(last+40);stop();
    if(j%24===0)labels.push({time:+elapsed.toFixed(2),mode:gameMode,alive:units.filter(x=>x.hp>0).length});
   }
   render=true;if(playing)draw(.016);stop();return snap();
  },
  sample:snap,
  results(){return {tally,moves,trans,labels,botActions,summary:snap(),startRec,after:items(),setupRec,
    resultText:Array.from(document.querySelectorAll('#result, #resultTitle, #resultText, #resultBox, #gameOver, #resultScreen')).filter(x=>!x.hidden&&x.getBoundingClientRect().width>0).map(x=>[x.id,x.innerText.slice(0,450)])};}
 };
})();
`;
async function main(){
 const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('bridge anchor');const page=src.replace(marker,probe+marker);
 const sha=crypto.createHash('sha256').update(src).digest('hex');
 const server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{for(const mode of keys){
  const p=await b.newPage({viewport:{width,height:360}}),errors=[],outgoing=[],trace=[];
  p.on('pageerror',e=>errors.push(String(e)));p.setDefaultTimeout(45000);
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>{outgoing.push(new URL(r.request().url()).hostname);return r.abort();});
  if(p.routeWebSocket)await p.routeWebSocket(/.*/,w=>w.close());
  let data;
  try{
   await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.nineQA);
   const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
   const l=await p.evaluate(([mode,seed,l])=>nineQA.launch(mode,seed,l),[mode,seed,+(process.env.LEVEL||20)]);
   await p.waitForFunction(()=>nineQA.sample().playing&&window.__AFPBattleSceneFrameReady);
   const fair=await p.evaluate(()=>nineQA.auditFair()); if(fair)console.log('FAIR',mode,JSON.stringify(fair)); const initial=await p.evaluate(()=>nineQA.begin());await p.screenshot({path:path.join(out,mode+'-start.jpg'),quality:85,timeout:45000});
   let at;
   for(let k=0;k<85;k++){at=await p.evaluate(()=>nineQA.next(80));trace.push(at);
    if(k===2||k===5&&mode==='echo'||k===4&&mode==='boss')await p.screenshot({path:path.join(out,mode+'-battle.jpg'),quality:86});
    if(!at.playing)break;if(at.paused&&!at.wave?.waiting)break;
   }
   data=await p.evaluate(()=>nineQA.results());Object.assign(data,{fair,initial,launch:l,trace,errors,sha,mode,width,low,outgoing:[...new Set(outgoing)]});
   await p.screenshot({path:path.join(out,mode+'-end.jpg'),quality:87});
  }catch(e){data={mode,sha,width,low,error:String(e),errors,trace};console.error(mode,e.message);}
  fs.writeFileSync(path.join(out,mode+'.json'),JSON.stringify(data,null,2));
  console.log(mode,JSON.stringify({status:data.error?'error':data.tally?.length===1&&!data.errors?.length&&!data.summary?.errors?'terminal':'open',t:data.summary?.time,r:data.tally?.[0]?.result,why:data.tally?.[0]?.why,cards:data.moves?.filter(x=>x.type).length,spells:data.moves?.filter(x=>x.spell).length,kind:data.initial?.snap?.kind,flag:data.tally?.[0]?.snap?.flag?.score,waves:data.trans?.length,e:data.errors?.length}));
  await p.close();
 }}finally{await b.close();server.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1});

