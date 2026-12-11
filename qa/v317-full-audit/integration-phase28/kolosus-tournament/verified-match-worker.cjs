'use strict';
// Run only in the isolated verifier process. The relay must not hold this DB role.
const {execFile}=require('node:child_process');
const {join}=require('node:path');
const {readInputs}=require('./verifier-inputs.cjs');

function createHeadlessReplay({htmlPath,starterSha256,opponentSha256,chromium='/usr/bin/chromium',python='python3'}){
 if(!htmlPath||!/^[a-f0-9]{64}$/.test(starterSha256||''))throw Error('approved_starter_required');
 if(opponentSha256!==undefined&&!/^[a-f0-9]{64}$/.test(opponentSha256))throw Error('approved_opponent_required');
 const args=[join(__dirname,'headless-result.audit.py'),htmlPath,'--worker',starterSha256];
 if(opponentSha256!==undefined)args.push(opponentSha256);
 return inputs=>new Promise((resolve,reject)=>{
   const worker=execFile(python,args,
     {timeout:120000,maxBuffer:65536,env:{PATH:process.env.PATH,LANG:'C.UTF-8',CHROMIUM:chromium}},(err,stdout)=>{
       if(err){reject(Error('independent_replay_failed',{cause:err}));return;}
       try{resolve(JSON.parse(stdout));}catch(error){reject(error);}
     });
   worker.stdin.on('error',reject);
   worker.stdin.end(JSON.stringify(inputs));
 });
}

function createVerifiedMatchWorker({verifierDb,replay}){
 if(!verifierDb||typeof replay!=='function')throw Error('verifier_unavailable');
 return async matchId=>{
   const input=await readInputs(verifierDb,matchId);
   const {plan,profileHash,engineBuildSha256}=input;
   const computed=await replay(input);
   const final=computed?.final;
   const elapsedMs=Math.round(computed?.elapsed*1000);
   if(computed?.engineBuildSha256!==engineBuildSha256||computed.consumed!==plan.actions.length||
      final?.reason!=='objective'||![0,1,2].includes(final.winnerSeat)||!/^[a-f0-9]{8}$/.test(final.hash||'')||
      !Number.isSafeInteger(elapsedMs)||elapsedMs<=0||elapsedMs>185000||elapsedMs>plan.observedDurationMs)
     throw Error('independent_terminal_required');

   const winner=final.winnerSeat===0?null:plan.players[final.winnerSeat-1];
   const record={
     kind:'server_verified',verified:true,confirmed:true,resultId:'verified:'+plan.matchId,
     matchId:plan.matchId,tournamentId:plan.tournamentId,players:plan.players,
     outcome:winner===null?'draw':'win',winner,elapsedMs,engineBuildSha256,
     terminalHash:final.hash,journalHash:plan.journalHash,profileHash
   };
   const {data,error}=await verifierDb.rpc('afp_kt_candidate_verified_put',{p_record:record});
   if(error||typeof data!=='boolean')throw Error('verified_result_write_failed');
   return {inserted:data,record};
 };
}
module.exports={createHeadlessReplay,createVerifiedMatchWorker};
