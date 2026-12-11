'use strict';
const bracket=require('./bracket.cjs');
const valid=x=>typeof x==='string'&&/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(x);
function need(ok,code){if(!ok)throw new Error(code)}
function account(user){need(user&&!user.isGuest&&valid(user.id),'authenticated_account_required');return user.id;}
// Server-only adapter; never expose adminClient to the game.
function createStore(adminClient){
 async function rpc(name,args){const r=await adminClient.rpc('afp_kt_candidate_'+name,args);if(r.error)throw new Error('tournament_storage_failed:'+String(r.error.message||'rpc_error'));return r.data;}
 return {create:body=>rpc('create',{p_body:body}),load:id=>rpc('load',{p_id:id}),find:uid=>rpc('find',{p_account:uid}),compareAndSwap:(id,revision,next)=>rpc('cas',{p_id:id,p_revision:revision,p_next:next})};
}
// Reads the persisted assignment; never accepts a client-selected opponent or seat.
async function assignment(store,user,matchId){const uid=account(user);need(valid(matchId),'invalid_match_id');const state=await store.find(uid);need(state,'tournament_not_found');const a=bracket.authorizeMatch(state,uid,matchId);return {tournamentId:a.tournamentId,matchId:a.id,account:uid,opponent:a.opponent,partySize:2,round:a.round};}
// This adapter intentionally rejects the production relay's verified:false result.
// A separate trusted match-record verifier must supply verified:true and matching IDs.
async function advance(store,tournamentId,resultId,readRecord,afterValidate){
 need(valid(tournamentId),'invalid_tournament_id');need(typeof readRecord==='function','verifier_unavailable');
 return bracket.transact(store,tournamentId,async s=>{
  let record;
  const next=await bracket.settle(s,resultId,async ref=>{
   const r=await readRecord(ref);if(!r||r.verified!==true||r.confirmed!==true||r.suspect||r.kind!=='server_verified')return null;
   record=r;return {authoritative:true,resultId:r.resultId,matchId:r.matchId,tournamentId:r.tournamentId,players:r.players,outcome:r.outcome,winner:r.winner};
  });
  // The authoritative receipt must also match the persisted bracket before any payout.
  // A CAS retry can repeat this callback, so its side effect must be idempotent.
  if(afterValidate)await afterValidate(record);
  return next;
 });
}
module.exports={createStore,assignment,advance};
