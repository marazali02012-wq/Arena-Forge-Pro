const fs=require('node:fs'),a=require('node:assert/strict'),vm=require('node:vm'),h=x=>require('node:crypto').createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2],'utf8');
const slice=(x,y)=>{const i=raw.indexOf(x),j=raw.indexOf(y,i);a(i>=0&&j>i);return raw.slice(i,j)};
const source=slice('function afIsAfkLoss(', '/* v3.34.27 BİRLEŞİK')+';(function(){'+
slice('const AF_MODE_REWARD_DEFS_V37858=', 'const afpBeginMatchBeforeModeRewardV37858=')+
slice('function afpApplyModeSpecificRewardV37858(', '/* v3.60.263: PES ETME');
const gate=slice("function endGame(v,customText='',options={}){", "  // v2.75 diagnostics");
const forfeit=slice("af263ForfeitRef=function(step,ctx,pen){", "// Public read-only bridge");
const resultLine=slice("  const reward=options.suppressRewards?", "  // v2.75: grantProgression writes");
function scenario(file,failedWrite,special=''){
 const initial={towerFloor:5,bestFloor:4,trophies:80,worldLevel:1,credits:1000,xp:0,level:30,wins:0,battles:0,shards:0};
 fs.writeFileSync(file,JSON.stringify(initial));
 const read=()=>JSON.parse(fs.readFileSync(file,'utf8'));
 const cold=(failAt=0)=>{
  const profile=read(), nodes={endIcon:{textContent:''},rewardLine:{textContent:''},endText:{textContent:''}}, noop=()=>{};
  const c={window:{},profile,af263ForfeitLastId:null,af330Match:{id:'synthetic-tower'},tutorialActive:false,af328Pending:null,playing:false,gameMode:'tower',af35MatchKind:'',af35Training:false,matchStats:{deployed:1,spells:0},enemySharedHP:1,af35AfterMatchRef:null,console,af328P:()=>({history:[]}),af328RecordBattle(){c.af328Pending={fixture:true}},awardHeroXP:()=>({hero:0,earned:0,leveled:[]}),af329RewardMul:()=>1,af35TrophyDelta:()=>0,recordLiveEventBattle:noop,recordDailyProgress:noop,af331TowerDrop:()=>null,af332Sel:()=>0,af332GiveShards:(_,n)=>{profile.shards+=n},AF332_HEROES:[{name:'fixture'}],af326SettleLevelRewards:()=>[],af132BattleRunes:()=>({}),af132RuneLine:()=>null,updateProfileUI:noop,renderDailyQuests:noop,renderWorldUI:noop,renderShopPanel:noop,renderGearPanel:noop,af332EndCard:noop,$:id=>nodes[id],count:0,images:[]};
  c.afpSeasonRestore=s=>{for(const k of Object.keys(profile))delete profile[k];Object.assign(profile,s)};
  c.saveProfile=()=>{const row=JSON.parse(JSON.stringify(profile)); c.images.push({success:++c.count!==failAt,row});if(c.count===failAt)return false;fs.writeFileSync(file,JSON.stringify(row));return true};
  // First follow-up write is the battle-history detail; season is mocked as a third write.
  c.af328AfterRewards=()=>{if(c.af328Pending){c.af328Pending=null;c.saveProfile()}};
  c.af328Badge=noop;c.afpSeasonPassAward=()=>c.saveProfile();c.afpSeRecord=noop;
  vm.createContext(c);vm.runInContext(gate+"playing=false;const isDraw=v===null,won=v===true; $('endIcon').textContent=won?'🏆':isDraw?'⚖':'🛡️';"+resultLine+"return reward;}"+source+forfeit+'})();',c);
  return {c,nodes};
 };
 const loss=cold();loss.c.playing=true;loss.c.endGame(false);
 const before=read();a.deepEqual([before.towerFloor,before.bestFloor,before.credits,before.xp,before.afpModeRewards.tower.lastStage,before.afpModeRewards.tower.tokens],[5,4,1040,35,5,0]);
 const retry=cold(failedWrite);retry.c.playing=true;
 if(special==='forfeit'){
  const captured=retry.c.af263ForfeitRef('capture');a.equal(captured.mode,'tower');
  retry.c.endGame(false,'', {suppressRewards:true,forfeit:true});a.equal(retry.c.count,0);a.deepEqual(read(),before);
  retry.c.af263ForfeitRef('record',captured,0);const ad=read();const r=ad.afpModeRewards.tower;
  a.deepEqual([ad.towerFloor,ad.credits,ad.xp,ad.battles,r.tokens,r.losses,r.lastResult],[5,1040,35,1,0,2,'loss']);
  retry.c.af263ForfeitRef('record',captured,0);a.deepEqual(read(),ad);
  for(let n=0;n<2;n++)a.deepEqual(cold().c.profile,ad);
  return {ordinaryEndWrites:0,forfeitLossesAdded:1,rewardTokens:0,coldOpens:2};
 }
 if(special==='activeUnknown'||special==='suppressed'){
  if(special==='activeUnknown')retry.c.window.__AFPOnlineContext={active:true,role:'unknown'};
  retry.c.endGame(true,'',special==='suppressed'?{suppressRewards:true}:{});
  a.equal(retry.c.count,0);a.deepEqual(read(),before);for(let n=0;n<2;n++)a.deepEqual(cold().c.profile,before);
  return {writes:0,coldOpens:2};
 }
 const reward=retry.c.endGame(true), after=read();
 if(failedWrite===1){
  a.equal(retry.c.count,1);a.deepEqual(after,before);a.equal(retry.c.af328Pending,null);
  a.deepEqual(JSON.parse(JSON.stringify(retry.c.profile)),before);
  a.match(retry.nodes.rewardLine.textContent,/kaydedilemedi/);a.equal(reward.creditGain,0);a.equal(reward.gain,0);
 }else{
  a.deepEqual([after.towerFloor,after.bestFloor,after.credits,after.xp,after.shards,after.afpModeRewards.tower.lastStage,after.afpModeRewards.tower.tokens,after.battles],[6,5,1200,135,4,5,4,2]);
  a(retry.c.images.every(({row:s})=>s.towerFloor===6&&s.afpModeRewards.tower.tokens===4));
  a.match(retry.nodes.rewardLine.textContent,/\+4 Kule Mührü/);
 }
 const writeCount=retry.c.count;retry.c.endGame(true);a.equal(retry.c.count,writeCount);a.deepEqual(read(),after);
 for(let n=0;n<2;n++){const reopen=cold();reopen.c.endGame(true);a.deepEqual(reopen.c.profile,after);a.equal(reopen.c.count,0);}
 return {failedWrite,after:[after.towerFloor,after.credits,after.xp,after.shards,after.afpModeRewards.tower.tokens],writes:retry.c.images.map(x=>x.success),coldOpens:2};
}
const path=require('node:path');
console.log(JSON.stringify({html:h(raw),snippets:h(source+resultLine),normal:scenario(path.join(__dirname,'normal.json'),0),firstMainFails:scenario(path.join(__dirname,'fault1.json'),1),secondFollowupFails:scenario(path.join(__dirname,'fault2.json'),2),forfeit:scenario(path.join(__dirname,'forfeit.json'),0,'forfeit'),activeUnknown:scenario(path.join(__dirname,'online.json'),0,'activeUnknown'),suppressed:scenario(path.join(__dirname,'suppressed.json'),0,'suppressed'),scope:'Exact progression, result save guards and collectible wrapper over synthetic terminal/local file dependencies; no whole app, physical Android or live testing'},null,2));
