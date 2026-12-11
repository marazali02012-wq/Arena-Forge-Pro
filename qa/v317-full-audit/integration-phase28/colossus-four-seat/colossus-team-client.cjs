'use strict';
// QA-only four-seat client controller. Does not invoke the two-seat game engine.
// Transport authenticates the account and delivers only its own resource frame.
const copy=x=>structuredClone(x);
const need=(ok,code)=>{if(!ok)throw Error(code);};
const team=seat=>seat<=2?'A':'B';
const validSeat=n=>Number.isInteger(n)&&n>=1&&n<=4;
const validResult=r=>r&&['A','B','draw'].includes(r.winner)&&typeof r.reason==='string'&&r.reason.length>0;
class TeamClient {
 #room;#seat;#send;#state=null;#snapshot=null;#cursor=0;#ownSeq=0;#pending=null;#resuming=false;#online=true;#result=null;
 constructor({roomId,seat,send}){need(typeof roomId==='string'&&roomId&&validSeat(seat)&&typeof send==='function','invalid_client');this.#room=roomId;this.#seat=seat;this.#send=send;}
 #stateCheck(s){need(s?.roomId===this.#room&&Array.isArray(s.players)&&s.players.length===4&&s.players.every((p,i)=>p.seat===i+1&&p.team===team(i+1)&&Number.isSafeInteger(p.lastSeq)&&p.lastSeq>=0),'wrong_room_state');}
 #event(e){need(e?.roomId===this.#room&&validSeat(e.seat)&&e.team===team(e.seat)&&Number.isSafeInteger(e.serverSequence)&&Number.isSafeInteger(e.clientSequence)&&e.clientSequence>=1,'invalid_event');if(e.serverSequence<=this.#cursor)return;need(e.serverSequence===this.#cursor+1,'event_gap');if(e.seat===this.#seat){need(e.clientSequence===this.#ownSeq+1,'own_sequence_gap');if(this.#pending)need(this.#pending.sequence===e.clientSequence,'pending_conflict');this.#ownSeq=e.clientSequence;this.#pending=null;}this.#cursor=e.serverSequence;}
 accept(f){need(f&&typeof f.type==='string','invalid_frame');
  switch(f.type){
   case 'waiting':return;
   case 'matched':case 'rejoined':{this.#stateCheck(f.state);need(f.player?.seat===this.#seat&&f.player.team===team(this.#seat),'wrong_seat');this.#state=copy(f.state);this.#online=true;return;}
   case 'state':case 'battle_start':this.#stateCheck(f.state);this.#state=copy(f.state);return;
   case 'command':need(!this.#resuming,'live_before_replay_end');this.#event(f.event);return;
   case 'replay':need(this.#resuming&&Array.isArray(f.events),'unexpected_replay');for(const e of f.events)this.#event(e);return;
   case 'replay_end':need(this.#resuming&&f.through===this.#cursor,'replay_gap');need(this.#state?.players[this.#seat-1].lastSeq===this.#ownSeq,'resume_sequence_mismatch');this.#pending=null;this.#resuming=false;return;
   case 'pilot_snapshot':{
    const s=f.shared;need(f.roomId===this.#room&&f.seat===this.#seat&&s?.objective?.roomId===this.#room&&Number.isSafeInteger(s.tick)&&s.tick>=0&&Number.isSafeInteger(s.sequence)&&s.sequence>=0&&Array.isArray(s.units)&&typeof f.fingerprint==='string'&&f.own&&Array.isArray(f.own.hand),'wrong_snapshot');
    if(this.#snapshot&&(s.tick<this.#snapshot.shared.tick||s.sequence<this.#snapshot.shared.sequence))return;
    if(this.#snapshot&&s.tick===this.#snapshot.shared.tick&&s.sequence===this.#snapshot.shared.sequence)need(f.fingerprint===this.#snapshot.fingerprint,'conflicting_tick');
    if(s.result)need(validResult(s.result),'invalid_result');
    this.#snapshot=copy(f);return;
   }
   case 'battle_end':need(validResult(f.result)&&this.#snapshot?.shared.result&&JSON.stringify(this.#snapshot.shared.result)===JSON.stringify(f.result),'unconfirmed_result');if(this.#result){need(JSON.stringify(this.#result)===JSON.stringify(f.result),'conflicting_result');return;}this.#result=copy(f.result);this.#pending=null;this.#resuming=false;return;
   case 'connection_replaced':this.#online=false;return;
   default:throw Error('unsupported_frame');
  }
 }
 ready(){need(this.#online&&this.#state?.phase==='matched','not_matched');this.#send({type:'ready'});}
 setup(deck){need(this.#online&&this.#state?.phase==='setup'&&Array.isArray(deck)&&deck.length===12,'not_setup');this.#send({type:'setup',data:{deck:deck.slice()}});}
 play(cardId,lane,x){need(this.#online&&!this.#resuming&&!this.#pending&&!this.#result&&!this.#snapshot?.shared.result&&this.#state?.phase==='started'&&this.#snapshot&&this.#snapshot.shared.sequence===this.#cursor,'not_playable');const c=this.#snapshot.own.hand.find(c=>c.id===cardId);need(c&&c.cost<=this.#snapshot.own.gold&&Number.isInteger(lane)&&lane>=0&&lane<=2&&Number.isFinite(x)&&x>=0&&x<=1,'invalid_play');const cmd={type:'command',sequence:this.#ownSeq+1,data:{type:'play',cardId,lane,x}};this.#pending=cmd;try{this.#send(copy(cmd));}catch(e){this.#pending=null;throw e;}return cmd.sequence;}
 // A transport rejection (not a successful server event) releases the pending request.
 rejected(){this.#pending=null;}
 disconnected(){this.#online=false;}
 resume(){need(!this.#online&&!this.#result,'invalid_resume');this.#resuming=true;return this.#cursor;}
 view(){const f=this.#snapshot;if(!f)return null;const s=f.shared,flip=this.#seat>2,ownTeam=team(this.#seat),o=s.objective;return copy({roomId:this.#room,seat:this.#seat,team:ownTeam,tick:s.tick,sequence:s.sequence,fingerprint:f.fingerprint,units:s.units.map(u=>({...u,x:flip?1-u.x:u.x,team:team(u.seat)===ownTeam?'ally':'enemy',isOwner:u.seat===this.#seat})),objective:{...o,x:flip?1-o.x:o.x,control:flip?-o.control:o.control,owner:o.owner===null?null:o.owner===ownTeam?'ally':'enemy',score:{ally:o.score[ownTeam],enemy:o.score[flip?'A':'B']}},own:f.own,result:this.#result?{...this.#result,outcome:this.#result.winner==='draw'?'draw':this.#result.winner===ownTeam?'win':'loss'}:null});}
 cursor(){return this.#cursor;}
}
if(typeof module==='object'&&module.exports)module.exports={TeamClient};
else globalThis.AFPColossusTeamClientQA=TeamClient;
