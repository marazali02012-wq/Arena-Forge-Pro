'use strict';
// Isolated 2v2 room state core. Not a production socket handler, combat referee or reward service.
// All user IDs MUST come from verified server authentication. Only the server may call close().
const reject = code => { throw new Error(code); };
class ColossusRoom {
  #players; #phase='matched'; #seq=0; #end=null;
  constructor({roomId, userIds, validateSetup, validateCommand}) {
    if(typeof roomId!=='string'||!roomId||!Array.isArray(userIds)||userIds.length!==4||userIds.some(id=>typeof id!=='string'||!id.trim())||new Set(userIds).size!==4) reject('invalid_room');
    if(typeof validateSetup!=='function'||typeof validateCommand!=='function') reject('missing_validator');
    this.roomId=roomId;this.validateSetup=validateSetup;this.validateCommand=validateCommand;
    this.#players=userIds.map((id,i)=>({id,seat:i+1,team:i<2?'A':'B',epoch:1,online:true,ready:false,setup:null,lastSeq:0}));
  }
  #member(id){const p=this.#players.find(p=>p.id===id);if(!p)reject('not_member');return p;}
  #active(id,epoch){const p=this.#member(id);if(!p.online||p.epoch!==epoch)reject('stale_connection');return p;}
  #open(){if(this.#phase==='ended')reject('ended');}
  #view(p){return {seat:p.seat,team:p.team,epoch:p.epoch,online:p.online,ready:p.ready,configured:p.setup!==null,lastSeq:p.lastSeq};}
  state(){return {roomId:this.roomId,phase:this.#phase,sequence:this.#seq,players:this.#players.map(p=>this.#view(p)),result:this.#end&&{...this.#end}};}
  ready(id,epoch){this.#open();const p=this.#active(id,epoch);if(this.#phase==='matched'){p.ready=true;if(this.#players.every(q=>q.ready&&q.online))this.#phase='setup';}return this.state();}
  setup(id,epoch,data){this.#open();const p=this.#active(id,epoch);if(this.#phase!=='setup')reject('wrong_phase');if(p.setup!==null)reject('duplicate_setup');const v=this.validateSetup(data,id);if(!v||typeof v!=='object')reject('invalid_setup');p.setup=structuredClone(v);return this.state();}
  start(){this.#open();if(this.#phase!=='setup'||!this.#players.every(p=>p.online&&p.ready&&p.setup!==null))reject('not_ready');this.#phase='started';return this.state();}
  command(id,epoch,sequence,data){this.#open();const p=this.#active(id,epoch);if(this.#phase!=='started')reject('wrong_phase');if(!Number.isSafeInteger(sequence)||sequence!==p.lastSeq+1)reject('invalid_sequence');const v=this.validateCommand(data,id,p.setup);if(!v||typeof v!=='object')reject('invalid_command');const action=structuredClone(v);p.lastSeq=sequence;return {roomId:this.roomId,serverSequence:++this.#seq,seat:p.seat,team:p.team,clientSequence:sequence,action};}
  disconnect(id,epoch){this.#open();const p=this.#active(id,epoch);p.online=false;return this.state();}
  rejoin(id){this.#open();const p=this.#member(id);if(p.online)reject('already_connected');p.online=true;p.epoch++;if(this.#phase==='matched'&&this.#players.every(q=>q.ready&&q.online))this.#phase='setup';return this.#view(p);}
  // Trusted server-only terminal signal. No client-result method or payout side effect.
  close({winner,reason}){if(!['A','B','draw'].includes(winner)||typeof reason!=='string'||!reason)reject('invalid_result');if(this.#end){if(this.#end.winner!==winner||this.#end.reason!==reason)reject('conflicting_result');return {...this.#end};}if(this.#phase!=='started')reject('wrong_phase');this.#end={winner,reason};this.#phase='ended';return {...this.#end};}
}
module.exports={ColossusRoom};
