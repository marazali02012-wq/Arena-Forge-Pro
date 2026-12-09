'use strict';
const {validateBossView}=require('../kolosus-shared-boss/boss.cjs');
// Receives only the already admitted authoritative match snapshot.
function createBossFinish(){
 let last=0,max=null,result=null;
 const read=()=>result?{...result}:null;
 return {
  read,
  observe(revision,raw){
   if(result||!Number.isSafeInteger(revision)||revision<=last)return null;
   const hp=validateBossView(raw);
   if(!hp||(max!==null&&hp.maxHp!==max))return null;
   if(max===null){if(hp.hp===0)return null;max=hp.maxHp;}
   last=revision;
   if(hp.hp>0)return null;
   result={eventId:'boss_defeated:'+revision,kind:'boss_defeated',atRevision:revision};
   return read();
  }
 };
}
module.exports={createBossFinish};
