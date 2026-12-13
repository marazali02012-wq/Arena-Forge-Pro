'use strict';
const {createFourSeatRoom}=require('./room.cjs');
const {teamCommand}=require('./team.cjs');

// One match per instance. The authenticated router supplies identity and match.
// Engine owns hand validation, combat, targeting, boss and final verdict.
function createSession(matchId, engine, journal) {
  const room=createFourSeatRoom(), peers=new Map(), sequences=new Map();
  let chain=Promise.resolve();
  let started=false, result=null, revision=0;
  function publish(){
    revision++;
    const roster=room.snapshot(), failed=[];
    for(const [id,{socket,seat,team}] of peers){
      if(socket.readyState!==1) continue;
      const payload=JSON.stringify({type:result?'battle_result':started?'battle_state':'lobby',
        matchId,revision,seat,team,roster,lastSeq:sequences.get(id)||0,
        state:started?engine.viewFor(seat):null,result});
      try { socket.send(payload) } catch { failed.push(socket) }
    }
    // Close after broadcasting: a synchronous close can publish a newer roster.
    for(const socket of failed){
      if(socket.readyState===1)socket.terminate();
    }
  }
  async function refresh(){
    if(!started||result)return;
    const verdict=engine.verdict();
    if(verdict && ['A','B','draw'].includes(verdict.winner)){
      const write=journal.commit(matchId,[...peers.keys()],verdict.winner);
      if(write?.then)await write;
      result=Object.freeze({matchId,winner:verdict.winner});
    }
    publish();
  }
  function attach(id,socket){
    const old=peers.get(id);
    const entry=old?room.reconnect(id,old.generation):room.join(id);
    if(!entry.ok)return entry;
    const {seat,team,generation}=entry;
    peers.set(id,{socket,seat,team,generation});
    socket.once('close',()=>{
      if(room.disconnect(id,generation).ok)publish();
    });
    socket.on('message',raw=>{
      chain=chain.then(async()=>{
        if(result||raw.length>4096||!room.checkConnection(id,generation).ok)return;
        let msg;
        try{msg=JSON.parse(raw)}catch{return}
        if(msg?.matchId!==matchId)return;
        if(!started && msg.type==='ready'){
          if(room.ready(id,generation).phase==='started'){
            await engine.start(room.snapshot().players);
            started=true;
          }
          publish();
          return;
        }
        if(!started||msg.type!=='play'||msg.seq!==(sequences.get(id)||0)+1)return;
        const {cardId,lane,x}=msg;
        if(!Number.isInteger(lane)||lane<0||lane>2||!Number.isFinite(x)||x<0||x>1||
           !(Number.isSafeInteger(cardId)||typeof cardId==='string'))return;
        if(await engine.play(seat,teamCommand(team,{cardId,lane,x}))){
          sequences.set(id,msg.seq);
          await refresh();
        }else if(socket.readyState===1){
          socket.send(JSON.stringify({type:'play_rejected',matchId,seq:msg.seq}));
        }
      }).catch(()=>socket.close(1011));
    });
    publish();
    return entry;
  }
  function restore(users,events){
    revision=Date.now();
    for(const id of users){
      const entry=room.join(id);
      peers.set(id,{...entry,socket:{readyState:3}});
      room.ready(id,entry.generation);
    }
    for(const [id,p] of peers)room.disconnect(id,p.generation);
    for(const event of events){
      const [,play]=JSON.parse(event.input);
      if(play){
        const id=users[play[0]-1];
        sequences.set(id,(sequences.get(id)||0)+1);
      }
    }
    chain=engine.start().then(async()=>{started=true;await refresh()});
    return chain;
  }
  return {attach,refresh,restore,idle:()=>chain,step(fn){chain=chain.then(async()=>{if(started&&!result){await fn(room.snapshot());await refresh()}});return chain}};
}
module.exports={createSession};
