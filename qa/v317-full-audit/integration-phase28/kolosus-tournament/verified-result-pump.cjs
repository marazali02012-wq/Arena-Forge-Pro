'use strict';
const {advance}=require('./binding.cjs');
function createResultReader(adminClient){
 async function rpc(name,args){const r=await adminClient.rpc('afp_kt_candidate_verified_'+name,args);if(r.error)throw Error('verified_result_read_failed');return r.data;}
 return {get:resultId=>rpc('get',{p_result_id:resultId}),pending:()=>rpc('pending',{})};
}
function createTrophySettler(adminClient){
 return async matchId=>{
   const {data,error}=await adminClient.rpc('afp_kt_candidate_settle_verified_trophies',{p_match:matchId});
   if(error||!data?.receipt||typeof data.newSettlement!=='boolean')throw Error('verified_trophy_settlement_unavailable');
   return data;
 };
}
function createResultPump({store,reader,settle=null,onError=()=>{}}){
 let running=false;
 return async function drain(){
  if(running)return {busy:true,applied:0,failed:0};
  running=true;let applied=0,failed=0;
  try{
   const pending=await reader.pending();
   if(!Array.isArray(pending))throw Error('invalid_pending_results');
   for(const r of pending){
    try{
     // Do not trust the pending list or any incoming match payload. Read the
     // immutable record through the verified-only store before transition.
     await advance(store,r.tournamentId,r.resultId,async id=>{
       const record=await reader.get(id);
       if(settle&&record?.verified===true&&record.confirmed===true&&!record.suspect&&record.kind==='server_verified'&&
          record.resultId===id&&record.tournamentId===r.tournamentId)await settle(record.matchId);
       return record;
     });
     applied++;
    }catch(e){failed++;onError(e);}
   }
   return {busy:false,applied,failed};
  }finally{running=false;}
 };
}
module.exports={createResultReader,createResultPump,createTrophySettler};
