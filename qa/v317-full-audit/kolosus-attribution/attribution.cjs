'use strict';
// Receives applied HP loss from the trusted combat event, never from a client.
function createBossAttribution(){
 const bySeat=[0,0,0,0];
 let unattributed=0;
 return {
  record(member,loss){
   if(!Number.isFinite(loss)||loss<=0)return false;
   const seat=member?.seat;
   if(!Number.isInteger(seat)||seat<1||seat>4||member.team!==(seat%2?'A':'B'))unattributed+=loss;
   else bySeat[seat-1]+=loss;
   return true;
  },
  read(){
   const A=bySeat[0]+bySeat[2],B=bySeat[1]+bySeat[3];
   return {A,B,unattributed,bySeat:[...bySeat],total:A+B+unattributed};
  }
 };
}
if(typeof module!=='undefined')module.exports={createBossAttribution};
