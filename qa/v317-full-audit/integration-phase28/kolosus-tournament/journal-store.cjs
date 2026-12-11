'use strict';
// Bounded readback-independent save. No receipt creation or reward promotion.
function createJournalStore(adminClient){
 async function save(body){
  if(!body||body.verified!==false)return {ok:false,code:'invalid_journal'};
  try{const r=await adminClient.rpc('afp_kt_candidate_journal_put',{p_body:body});
   if(r.error||typeof r.data!=='string'||!/^[0-9a-f]{64}$/.test(r.data))return {ok:false,code:'journal_persist_failed'};
   return {ok:true,journalHash:r.data};
  }catch{return {ok:false,code:'journal_persist_failed'};}
 }
 return {save};
}
module.exports={createJournalStore};
