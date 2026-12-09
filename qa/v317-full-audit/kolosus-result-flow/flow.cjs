'use strict';
const path=require('node:path'),{spawnSync}=require('node:child_process');
const {validateBossView}=require('../kolosus-shared-boss/boss.cjs');
function createResultFlow(db,match){
 function store(op,data){
  const run=spawnSync(process.env.QA_PYTHON||'python',[path.join(__dirname,'store_cli.py'),op,db,match],
   {input:data===undefined?'':JSON.stringify(data),encoding:'utf8',timeout:8000});
  if(run.status!==0||run.error)throw Error('receipt store did not commit');
  return JSON.parse(run.stdout);
 }
 let receipt=store('read'),max=null,lastActiveRevision=0;
 function read(){return receipt?{eventId:receipt.event_id,kind:'boss_defeated',atRevision:receipt.revision,
   receipt:JSON.parse(JSON.stringify(receipt))}:null;}
 function observe(revision,raw,evidence){
  const b=validateBossView(raw);
  if(b===undefined)throw Error('invalid boss health');
  if(receipt){
   if(b?.hp!==0)throw Error('already finished');
   return read();
  }
  if(!Number.isSafeInteger(revision)||revision<=lastActiveRevision)throw Error('stale revision');
  if(b===null)return null;
  if(max!==null&&max!==b.maxHp)throw Error('boss identity drift');
  if(b.hp>0){max=b.maxHp;lastActiveRevision=revision;return null;}
  if(max===null)throw Error('cannot finish before positive HP');
  const finish={eventId:'boss_defeated:'+revision,kind:'boss_defeated',atRevision:revision};
  const reply=store('seal',{...evidence,finish,finalHP:0});
  if(!['created','existing'].includes(reply?.status)||!reply.receipt)throw Error('receipt conflict');
  receipt=reply.receipt;
  return read();
 }
 return {read,observe};
}
module.exports={createResultFlow};
