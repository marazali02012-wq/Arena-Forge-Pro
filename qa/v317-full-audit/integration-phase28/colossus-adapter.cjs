'use strict';
const {ColossusRoom}=require('./colossus-room.cjs');
// Isolated test adapter. Transport owns socket IDs and authentication, never the client.
class ColossusAdapter {
  #connections=new Map(); #room=null; #ids; #options;
  constructor({roomId,userIds,validateSetup,validateCommand}) {
    this.#ids=[...userIds];this.#options={roomId,userIds:[...userIds],validateSetup,validateCommand};
    if(this.#ids.length!==4||new Set(this.#ids).size!==4)throw new Error('invalid_roster');
  }
  #send(socket,type,data){return {socket,frame:{type,...data}};}
  #broadcast(type,data){return [...this.#connections.keys()].map(s=>this.#send(s,type,data));}
  #state(){return this.#broadcast('state',{state:this.#room.state()});}
  #maybeStart(){const s=this.#room.state();if(s.phase==='setup'&&s.players.every(p=>p.online&&p.ready&&p.configured)){this.#room.start();return this.#broadcast('battle_start',{state:this.#room.state()});}return [];}
  connect(socket,id){
    if(typeof socket!=='string'||!socket||this.#connections.has(socket))throw new Error('invalid_socket');
    if(!this.#ids.includes(id))throw new Error('not_member');
    if([...this.#connections.values()].some(p=>p.id===id))throw new Error('already_connected');
    if(this.#room){const p=this.#room.rejoin(id);this.#connections.set(socket,{id,epoch:p.epoch});return [this.#send(socket,'rejoined',{player:p,state:this.#room.state()}),...this.#state(),...this.#maybeStart()];}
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
      case 'command':return this.#broadcast('command',{event:this.#room.command(p.id,p.epoch,message.sequence,message.data)});
      default:throw new Error('unsupported_message');
    }
  }
  // Trusted test referee only. This is not exposed by receive().
  finish(result){if(!this.#room)throw new Error('not_matched');const old=this.#room.state().phase;const terminal=this.#room.close(result);return old==='ended'?[]:this.#broadcast('battle_end',{result:terminal});}
}
module.exports={ColossusAdapter};
