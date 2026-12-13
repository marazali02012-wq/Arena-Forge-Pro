'use strict';
const {createQueue}=require('./queue.cjs');
function gateway({authClient,buildId,protocol,occupied,createMatch,ttl=60000}){
 const queue=createQueue(createMatch);
 async function join(ws,m){
   if(m.buildId!==buildId||m.protocolVersion!==protocol)throw Error('client_update_required');
   if(m.type==='rejoin'&&!m.matchId)throw Error('missing_match');
   if(typeof m.accessToken!=='string'||m.accessToken.length>8192||m.accessToken.startsWith('guest:'))throw Error('account_required');
   let response;
   try{response=await authClient.auth.getUser(m.accessToken)}catch{throw Error('auth_unavailable')}
   const user=response?.data?.user;
   if(response?.error||!user?.id||user.is_anonymous)throw Error('account_required');
   if(ws.readyState!==1)return;
   if(occupied(user.id))throw Error('account_already_in_queue_or_match');
   ws.userId=user.id;ws.modeId='colossus';ws.fourSeat=true;
   if(!queue.route(user.id,ws,m)){ws.close(1008,'unsupported queue');return}
   // A player waiting only for a free referee room is not expired: the queue clock restarts while every room is busy.
   let timer;
   const arm=()=>{timer=setTimeout(()=>{
     if(ws.fourMatched)return;
     if(queue.waitingForRoom(user.id))return arm();
     ws.close(4000,'queue expired');
   },ttl);timer.unref()};
   arm();
   ws.once('close',()=>clearTimeout(timer));
 }
 return {join,has:queue.has,status:createMatch.status};
}
module.exports={gateway};
