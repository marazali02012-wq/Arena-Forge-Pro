'use strict';
const {ColossusRoom}=require('./colossus-room.cjs');
// Isolated test adapter. Transport owns socket IDs and authentication, never the client.
class ColossusAdapter {
  #connections=new Map(); #room=null; #ids; #options; #journal=[]; #journalLimit;
  constructor({roomId,userIds,validateSetup,validateCommand,journalLimit=2048}) {
    if(!Number.isSafeInteger(journalLimit)||journalLimit<1||journalLimit>4096)throw new Error('invalid_journal_limit');this.#journalLimit=journalLimit;
    this.#ids=[...userIds];this.#options={roomId,userIds:[...userIds],validateSetup,validateCommand};
    if(this.#ids.length!==4||new Set(this.#ids).size!==4)throw new Error('invalid_roster');
  }
  #send(socket,type,data){return {socket,frame:{type,...data}};}
  #broadcast(type,data){return [...this.#connections.keys()].map(s=>this.#send(s,type,data));}
  #state(){return this.#broadcast('state',{state:this.#room.state()});}
  #maybeStart(){const s=this.#room.state();if(s.phase==='setup'&&s.players.every(p=>p.online&&p.ready&&p.configured)){this.#room.start();return this.#broadcast('battle_start',{state:this.#room.state()});}return [];}
  connect(socket,id,afterSequence,{replaceExisting=false}={}){
    if(typeof socket!=='string'||!socket||this.#connections.has(socket))throw new Error('invalid_socket');
    if(!this.#ids.includes(id))throw new Error('not_member');
    const previous=[...this.#connections].find(([,p])=>p.id===id);
    // Only the authenticated transport may opt in to replacing its own old connection.
    if(previous&&(!replaceExisting||!this.#room))throw new Error('already_connected');
    if(this.#room){
      const state=this.#room.state(),through=state.sequence;
      if(!Number.isSafeInteger(afterSequence)||afterSequence<0||afterSequence>through)throw new Error('invalid_replay_cursor');
      // A final result is readable even after gameplay replay history expires.
      // Keep the returning player out of the finished room's connection map.
      if(state.phase==='ended')return [this.#send(socket,'battle_end',{result:state.result})];
      const oldest=this.#journal[0]?.serverSequence??through+1;
      if(afterSequence<oldest-1)throw new Error('replay_history_unavailable');
      const missing=this.#journal.filter(e=>e.serverSequence>afterSequence);
      // Validate the replay window before evicting anything. No asynchronous gap.
      const replaced=[];
      if(previous){
        const [oldSocket,old]=previous;
        this.#room.disconnect(id,old.epoch);this.#connections.delete(oldSocket);
        replaced.push(this.#send(oldSocket,'connection_replaced',{}));
      }
      const p=this.#room.rejoin(id);this.#connections.set(socket,{id,epoch:p.epoch});
      const replay=[];
      for(let i=0;i<missing.length;i+=32)replay.push(this.#send(socket,'replay',{events:structuredClone(missing.slice(i,i+32))}));
      return [...replaced,this.#send(socket,'rejoined',{player:p,state:this.#room.state()}),...replay,this.#send(socket,'replay_end',{through}),...this.#state(),...this.#maybeStart()];
    }
    this.#connections.set(socket,{id,epoch:1});
    if(this.#connections.size<4)return this.#broadcast('waiting',{count:this.#connections.size});
    this.#room=new ColossusRoom(this.#options);
    return [...this.#connections].map(([s,p])=>this.#send(s,'matched',{player:this.#room.state().players[this.#ids.indexOf(p.id)],state:this.#room.state()}));
  }
  disconnect(socket){const p=this.#connections.get(socket);if(!p)return [];this.#connections.delete(socket);if(!this.#room)return this.#broadcast('waiting',{count:this.#connections.size});if(this.#room.state().phase==='ended')return [];this.#room.disconnect(p.id,p.epoch);return this.#state();}
  receive(socket,message){const p=this.#connections.get(socket);if(!p)throw new Error('not_connected');if(!this.#room)throw new Error('not_matched');if(!message||typeof message!=='object'||Array.isArray(message))throw new Error('invalid_message');
    switch(message.type){
      case 'ready':this.#room.ready(p.id,p.epoch);return [...this.#state(),...this.#maybeStart()];
      case 'setup':this.#room.setup(p.id,p.epoch,message.data);return [...this.#state(),...this.#maybeStart()];
      case 'command':{
        const event=this.#room.command(p.id,p.epoch,message.sequence,message.data);
        this.#journal.push(structuredClone(event));if(this.#journal.length>this.#journalLimit)this.#journal.shift();
        return this.#broadcast('command',{event});
      }
      default:throw new Error('unsupported_message');
    }
  }
  // Trusted test referee only. This is not exposed by receive().
  finish(result){if(!this.#room)throw new Error('not_matched');const old=this.#room.state().phase;const terminal=this.#room.close(result);return old==='ended'?[]:this.#broadcast('battle_end',{result:terminal});}
}
module.exports={ColossusAdapter};
