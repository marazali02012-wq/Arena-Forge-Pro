'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const pin='bde23bbdc67d641790646c434cac67abfea3357e4966c1ead09f76eff2140d88';
function patch(src){
 assert.equal(createHash('sha256').update(src).digest('hex'),pin);
 function edit(a,b){assert.equal(src.split(a).length,2,a);src=src.replace(a,()=>b);}
 edit('function grantProgression(outcome,trophy=null){','let afpTowerAtomicHooks=null;\nfunction grantProgression(outcome,trophy=null,towerModeEligible=false){\n  const towerMode=towerModeEligible&&gameMode===\'tower\'&&afpTowerAtomicHooks?.mode()===\'tower\';\n  const towerStage=towerMode?afpTowerAtomicHooks.stage(\'tower\'):0;\n  const towerBefore=towerMode?JSON.parse(JSON.stringify(profile)):null;\n  const towerPending=towerMode?af328Pending:null;');
 edit('  const progressSaved=saveProfile();updateProfileUI();battleReward=gain;',`  // Commit the Doruk stage and its mode ledger in the same authoritative profile write.
  const towerAward=towerMode?afpTowerAtomicHooks.apply('tower',win,isDraw,towerStage):null;
  const progressSaved=saveProfile();
  if(towerMode&&progressSaved===false){
    afpSeasonRestore(towerBefore);af328Pending=towerPending;battleReward=0;towerRewardNote='';
    const note='Kule ilerlemesi ve ödüller kaydedilemedi; yeniden dene.';
    const line=$('rewardLine');if(line)line.textContent=note;
    try{updateProfileUI();}catch(_){}
    return {win,isDraw,gain:0,creditGain:0,cupActual:0,cupText:'ÖDÜL KAYDEDİLMEDİ',milestoneGains:[],levels:0,heroGrowth,towerRewardNote:'',saved:false,runes:{},towerSaveFailed:true,towerModeNote:note};
  }
  updateProfileUI();battleReward=gain;`);
 edit("  try{const rl=af132RuneLine(af132Runes);if(rl)$('rewardLine').textContent+=' · '+rl;}catch(_){}",
 `  try{const rl=af132RuneLine(af132Runes);if(rl)$('rewardLine').textContent+=' · '+rl;}catch(_){}
  if(towerAward){
    const {config:d,row,record:r}=towerAward;
    result.towerModeNote=row.tokens>0?d.icon+' MOD GANİMETİ: +'+row.tokens+' '+d.name+' (TOPLAM '+r.tokens+')':
      d.name+' kazanımı yok; bu maç '+(isDraw?'berabere':'mağlubiyet')+'.';
    $('rewardLine').textContent+=' · '+result.towerModeNote;
    try{window.__AFPModeRewardPanelRefreshV37858?.();}catch(_){}
  }`);
 const rewardCall="grantProgression(isDraw?null:won,options.__serverTrophy||null);if(!options.suppressRewards){af328AfterRewards();af328Badge();}if(!options.suppressRewards&&!options.forfeit)afpSeasonPassAward(isDraw?null:won,gameMode,!!options.forfeit||afIsAfkLoss(won,isDraw));try{if(!options.__afpGuildRaid&&(!options.__onlineAuthoritative||!options.suppressRewards))afpSeRecord";
 edit(rewardCall,"grantProgression(isDraw?null:won,options.__serverTrophy||null,!options.forfeit&&!(onlineCtx&&onlineCtx.active&&!options.__onlineAuthoritative));if(!options.suppressRewards&&!reward.towerSaveFailed){af328AfterRewards();af328Badge();}if(!options.suppressRewards&&!options.forfeit&&!reward.towerSaveFailed)afpSeasonPassAward(isDraw?null:won,gameMode,!!options.forfeit||afIsAfkLoss(won,isDraw));try{if(!reward.towerSaveFailed&&!options.__afpGuildRaid&&(!options.__onlineAuthoritative||!options.suppressRewards))afpSeRecord");
 edit("  const victoryPick=$('victoryPick');if(victoryPick){victoryPick.hidden=true;const oldChestResult=$('victoryPickResult');if(oldChestResult)oldChestResult.textContent='';}if(won&&!options.suppressRewards)afRenderVictoryPick();",
 `  if(reward.towerSaveFailed)$('endText').textContent=reward.towerModeNote;
  else if(reward.towerModeNote)$('endText').textContent+=' · '+reward.towerModeNote;
  const victoryPick=$('victoryPick');if(victoryPick){victoryPick.hidden=true;const oldChestResult=$('victoryPickResult');if(oldChestResult)oldChestResult.textContent='';}if(won&&!options.suppressRewards&&!reward.towerSaveFailed)afRenderVictoryPick();`);
 edit('const afpEndGameBeforeModeRewardV37858=endGame;',`// Bridge private reward helpers to the existing progression code without globals.
afpTowerAtomicHooks=Object.freeze({mode:afpModeRewardModeV37858,stage:afpModeRewardStageV37858,apply:afpApplyModeSpecificRewardV37858});
const afpEndGameBeforeModeRewardV37858=endGame;`);
 edit('  if(mode&&!suppressed){\n   const icon=','  if(mode&&(mode!==\'tower\'||!afpTowerAtomicHooks)&&!suppressed){\n   const icon=');
 return src;
}
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx',mode:0o600});
module.exports=patch;
