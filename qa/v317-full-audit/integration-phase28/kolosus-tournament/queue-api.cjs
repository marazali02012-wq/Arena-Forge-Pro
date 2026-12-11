'use strict';
const bracket=require('./bracket.cjs');
const {createStore}=require('./binding.cjs');
const valid=x=>typeof x==='string'&&/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(x);
function queueStore(adminClient){
 const base=createStore(adminClient);
 async function rpc(name,args){const r=await adminClient.rpc('afp_kt_candidate_'+name,args);if(r.error)throw new Error('tournament_storage_failed:'+String(r.error.message||'rpc_error'));return r.data;}
 return {...base,queue:body=>rpc('queue',{p_body:body}),last:uid=>rpc('last',{p_account:uid})};
}
const noState=()=>({status:'not_joined'});
function account(user){if(!user||user.isGuest||!valid(user.id))throw Error('authenticated_account_required');return user.id;}
async function state(store,user){const uid=account(user);const s=await store.find(uid)||await store.last(uid);return s?bracket.view(s,uid):noState();}
async function join(store,user){
 const uid=account(user);
 for(let i=0;i<16;i++){
  const active=await store.find(uid);if(active)return bracket.view(active,uid);
  const id=await store.queue(bracket.create());
  if(!valid(id))throw Error('queue_unavailable');
  try{
   const next=await bracket.transact(store,id,s=>bracket.join(s,uid));return bracket.view(next,uid);
  }catch(e){
   if(!/queue_closed|retry_conflict|account_in_other_tournament/.test(String(e.message)))throw e;
  }
 }
 throw Error('queue_retry');
}
async function leave(store,user){
 const uid=account(user),active=await store.find(uid);if(!active)return noState();
 await bracket.transact(store,active.id,s=>bracket.leave(s,uid));return noState();
}
// Mounted only when the isolated feature flag is enabled. Account always from
// the existing server authenticate function, not URL/body fields.
function createApi({store,authenticate,json}){
 return async function handle(req,res){
  const match=/^\/api\/v1\/kolosus\/(state|join|leave)$/.exec(req.url||'');
  if(!match)return json(res,404,{error:'not_found'});
  const op=match[1],method=op==='state'?'GET':'POST';
  if(req.method!==method)return json(res,405,{error:'method_not_allowed'});
  const token=/^Bearer ([^\s]+)$/i.exec(String(req.headers?.authorization||''))?.[1];
  let user;
  try{if(!token)throw Error('missing_token');user=await authenticate(token);account(user);}
  catch{return json(res,401,{error:'authenticated_account_required'});}
  try{
   // Body fields deliberately ignored. Only authenticated identity may join.
   const result=await ({state,join,leave})[op](store,user);
   return json(res,200,{state:result});
  }catch(e){
   const code=String(e.message||'');
   if(/active_tournament/.test(code))return json(res,409,{error:'active_tournament'});
   if(/queue_retry|retry_conflict/.test(code))return json(res,409,{error:'queue_retry'});
   return json(res,503,{error:'tournament_unavailable'});
  }
 };
}
module.exports={queueStore,state,join,leave,createApi};
