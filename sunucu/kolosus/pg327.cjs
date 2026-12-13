'use strict';
const {createHash}=require('node:crypto');
const pin='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
async function postgresJournal(admin,env=process.env){
 const ID=require('../headless/rng-split.cjs').engineId(pin,env,env.AFP_REFEREE_ENGINE==='vm');
 let room=null,seq=0,digest=null,users;
 async function rpc(op,data=null,hash=null){
   const out=await admin.rpc('afp_journal_four',{p_op:op,p_room:room,p_seq:seq,p_data:data,p_hash:hash});
   if(out.error||out.data==null)throw Error('journal_'+op+'_failed');
   return out.data;
 }
 const rows=await rpc('load');
 if(!Array.isArray(rows)||rows.length>1)throw Error('invalid_journal');
 const saved=rows.map(r=>{
   if(r.pin!==ID||!Number.isSafeInteger(r.seq)||r.seq<0||r.seq>36000)throw Error('invalid_journal');
   const setup=JSON.parse(r.setup);
   room=r.room;users=setup.users;seq=r.seq;digest=r.digest;
   if(seq&&!/^[a-f0-9]{64}$/.test(digest))throw Error('missing_digest');
   const events=Array.from({length:seq},(_,i)=>({
     input:r.commands[i]??'[1,null,[]]',digest:i===seq-1?digest:null
   }));
   return {...setup,id:room,events};
 });
 return {
   rooms:()=>saved,
   async begin(id,setup){
     if(room)throw Error('journal_occupied');
     room=id;users=setup.users;seq=0;digest=null;
     if(await rpc('open',JSON.stringify(setup),ID)!==0)throw Error('invalid_open');
   },
   async record(id,input,state,expected){
     if(id!==room)throw Error('wrong_room');
     const hash=createHash('sha256').update(JSON.stringify(state,(k,v)=>k==='snapshotSeq'?undefined:v)).digest('hex');
     if(expected!==undefined){
       if(expected!==null&&hash!==expected)throw Error('referee_replay_mismatch');
       return;
     }
     const raw=JSON.stringify(input);
     if(await rpc('step',raw==='[1,null,[]]'?null:raw,hash)!==seq+1)throw Error('invalid_seq');
     digest=hash;seq++;
   },
   async commit(id,roster,winner){
     if(room!==id||JSON.stringify(users)!==JSON.stringify(roster))throw Error('invalid_roster');
     if(typeof await rpc('finish',winner,digest)!=='boolean')throw Error('invalid_finish');
     room=null;
   },
   clean(){},async deliver(){return {pending:0}}
 };
}
module.exports={postgresJournal};
