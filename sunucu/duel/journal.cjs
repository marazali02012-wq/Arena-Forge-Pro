'use strict';
// PostgreSQL journal for the running native duels (one row per match, duel/journal.sql).
// Each room keeps its own sequence and digest, so matches never share journal state.
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
function duelJournal(admin,env=process.env){
 // Engine and randomness rule are part of the pin: a journal is replayed only by the rule that wrote it.
 const ID=require('../headless/rng-split.cjs').engineId(PIN,env,env.AFP_REFEREE_ENGINE==='vm');
 const rooms=new Map(); // room -> {seq,digest}
 async function rpc(op,room,seq,data=null,hash=null){
  const out=await admin.rpc('afp_journal_duel',{p_op:op,p_room:room,p_seq:seq,p_data:data,p_hash:hash});
  if(out.error||out.data==null){
   const e=Error('duel_journal_'+op+'_failed');
   // A refusal raised by the journal itself wrote nothing; any other failure may have.
   e.definite=/^(account_busy|journal_full|invalid_room)$/.test(out.error?.message??'');
   throw e;
  }
  return out.data;
 }
 const state=id=>{const r=rooms.get(id);if(!r)throw Error('wrong_room');return r};
 return {
  async load(){
   const rows=await rpc('load',null,0);
   if(!Array.isArray(rows)||rows.length>64)throw Error('invalid_duel_journal');
   const seen=new Set();
   const out=rows.map(r=>{
    if(r.pin!==ID||!Number.isSafeInteger(r.seq)||r.seq<0||r.seq>36000)throw Error('invalid_duel_journal');
    if(r.seq&&!/^[a-f0-9]{64}$/.test(r.digest))throw Error('missing_digest');
    const setup=JSON.parse(r.setup);
    // A player can be in one running duel only; overlapping rows are never replayed.
    for(const u of setup.users){if(seen.has(u))throw Error('invalid_duel_journal');seen.add(u)}
    const events=Array.from({length:r.seq},(_,i)=>r.commands[i]??null);
    return {...setup,id:r.room,events,digest:r.digest};
   });
   for(const r of rows)rooms.set(r.room,{seq:r.seq,digest:r.digest});
   return out;
  },
  async open(id,setup){
   if(rooms.has(id))throw Error('duel_journal_occupied');
   rooms.set(id,{seq:0,digest:null});
   try{if(await rpc('open',id,0,JSON.stringify(setup),ID)!==0)throw Error('invalid_open')}
   catch(e){rooms.delete(id);throw e}
  },
  async step(id,commands,hash){
   const r=state(id);
   if(await rpc('step',id,r.seq,commands?JSON.stringify(commands):null,hash)!==r.seq+1)throw Error('invalid_seq');
   r.seq++;r.digest=hash;
  },
  async finish(id,winner,captures){
   const r=state(id);
   const n=await rpc('finish',id,r.seq,JSON.stringify({winner,captures}),r.digest);
   rooms.delete(id);
   return n;
  },
  async abort(id){
   const r=rooms.get(id);
   if(!r)return;
   await rpc('abort',id,r.seq);
   rooms.delete(id);
  }
 };
}
module.exports={duelJournal};
