'use strict';
// PostgreSQL journal for one running native duel. Same shape as kolosus/pg327.cjs.
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
function duelJournal(admin,env=process.env){
 // Engine and randomness rule are part of the pin: a journal is replayed only by the rule that wrote it.
 const ID=require('../headless/rng-split.cjs').engineId(PIN,env,env.AFP_REFEREE_ENGINE==='vm');
 let room=null,seq=0,digest=null;
 async function rpc(op,data=null,hash=null){
  const out=await admin.rpc('afp_journal_duel',{p_op:op,p_room:room,p_seq:seq,p_data:data,p_hash:hash});
  if(out.error||out.data==null)throw Error('duel_journal_'+op+'_failed');
  return out.data;
 }
 return {
  async load(){
   const rows=await rpc('load');
   if(!Array.isArray(rows)||rows.length>1)throw Error('invalid_duel_journal');
   return rows.map(r=>{
    if(r.pin!==ID||!Number.isSafeInteger(r.seq)||r.seq<0||r.seq>36000)throw Error('invalid_duel_journal');
    if(r.seq&&!/^[a-f0-9]{64}$/.test(r.digest))throw Error('missing_digest');
    room=r.room;seq=r.seq;digest=r.digest;
    const events=Array.from({length:r.seq},(_,i)=>r.commands[i]??null);
    return {...JSON.parse(r.setup),id:r.room,events,digest:r.digest};
   });
  },
  async open(id,setup){
   if(room)throw Error('duel_journal_occupied');
   room=id;seq=0;digest=null;
   try{if(await rpc('open',JSON.stringify(setup),ID)!==0)throw Error('invalid_open')}
   catch(e){room=null;throw e}
  },
  async step(id,commands,hash){
   if(id!==room)throw Error('wrong_room');
   if(await rpc('step',commands?JSON.stringify(commands):null,hash)!==seq+1)throw Error('invalid_seq');
   seq++;digest=hash;
  },
  async finish(id,winner,captures){
   if(id!==room)throw Error('wrong_room');
   const n=await rpc('finish',JSON.stringify({winner,captures}),digest);
   room=null;
   return n;
  },
  async abort(id){
   if(id!==room)return;
   await rpc('abort');
   room=null;
  }
 };
}
module.exports={duelJournal};
