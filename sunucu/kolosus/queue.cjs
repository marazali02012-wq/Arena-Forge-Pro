'use strict';
const {randomUUID}=require('node:crypto');
// Route authenticated upgrades here before the normal two-seat handler.
// The ordinary queue owns every other mode and party size.
function createQueue(createMatch){
 const waiting=new Map(),active=new Map();
 for(const saved of createMatch.saved||[]){
   const {id,users}=saved;
   if(users.length!==4||new Set(users).size!==4||users.some(uid=>active.has(uid)))throw Error('invalid saved roster');
   const release=()=>{for(const uid of users)if(active.get(uid)?.id===id)active.delete(uid)};
   const session=createMatch(id,users,release,saved);
   for(const uid of users)active.set(uid,{id,session});
 }
 function route(userId,socket,request){
   if(request.modeId!=='colossus'||request.partySize!==4)return false;
   if(typeof userId!=='string'||!userId.trim()||userId!==userId.trim()||userId.length>128){
     socket.close(1008,'identity required');return true;
   }
   const current=active.get(userId);
   if(current){
     if(request.matchId!==current.id||!current.session.attach(userId,socket).ok)
       socket.close(1008,'invalid rejoin');
     return true;
   }
   if(request.matchId||waiting.has(userId)){socket.close(1008,'invalid queue entry');return true}
   waiting.set(userId,socket);
   socket.once('close',()=>{if(waiting.get(userId)===socket)waiting.delete(userId)});
   for(const [id,peer] of waiting)if(peer.readyState!==1)waiting.delete(id);
   if(waiting.size<4){
     for(const peer of waiting.values())peer.send(JSON.stringify({type:'queue_waiting',partySize:4,queueSize:waiting.size}));
     return true;
   }
   const id=randomUUID(),members=[...waiting];
   waiting.clear();
   const release=()=>{for(const [uid] of members)if(active.get(uid)?.id===id)active.delete(uid)};
   try{
     const session=createMatch(id,members.map(([uid])=>uid),release);
     for(const [uid,peer] of members){
       active.set(uid,{id,session});
       if(!session.attach(uid,peer).ok)throw Error('seat rejected');
     }
   }catch(err){
     release();
     for(const [,peer] of members)peer.close(1011,'room unavailable');
     throw err;
   }
   return true;
 }
 return {route,has:id=>active.has(id)||waiting.has(id)};
}
module.exports={createQueue};
