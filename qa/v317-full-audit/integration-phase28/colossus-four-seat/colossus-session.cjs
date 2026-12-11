'use strict';
// Isolated M01 battle session, NOT production or full-engine 2v2. Auth is external.
const crypto=require('node:crypto');
const {ColossusAdapter}=require('./colossus-adapter.cjs');
const {loadRules}=require('./colossus-resources.cjs');
const {loadDeployment}=require('./colossus-deploy.cjs');
const {loadField}=require('./colossus-field.cjs');
const M01='af37_kilicli_asker',MAX_TICKS=4500;
function loadSession(path){
 const {SeatResources,ids}=loadRules(path),{Deployment}=loadDeployment(path),{FieldPilot}=loadField(path);
 class Session {
  #adapter;#resources;#deploy;#field;#sockets=new Map();#users;#phase='waiting';#tick=0;#sequence=0;#last=null;#result=null;
  constructor({roomId,userIds,rosters,statsFor,seed}){
   if(!Array.isArray(userIds)||userIds.length!==4||new Set(userIds).size!==4||!Number.isSafeInteger(seed)||seed<1||seed>0xffffffff-3||typeof statsFor!=='function')throw Error('invalid_session');
   this.#users=userIds.slice();this.#resources=new SeatResources({mode:'duel'});this.#field=new FieldPilot(roomId);
   this.#deploy=new Deployment({userIds,resources:this.#resources,statsFor,seed});
   this.#adapter=new ColossusAdapter({roomId,userIds,validateSetup:(d,id)=>{
     try{this.#resources.setup(id,d.deck,new Set(rosters[id]),seed+userIds.indexOf(id));return {deck:d.deck.slice()};}catch(_){return null;}
   },validateCommand:(req,id)=>{
     // Never charge for cards this restricted pilot cannot simulate.
     const card=this.#resources.state(id).hand.find(c=>c.id===req?.cardId);
     if(card?.type!==M01)return null;
     return this.#deploy.play(id,req);
   }});
  }
  #observe(frames){if(frames.some(e=>e.frame.type==='battle_start'))this.#phase='started';for(const e of frames)if(e.frame.type==='command')this.#sequence=Math.max(this.#sequence,e.frame.event.serverSequence);return frames;}
  connect(socket,id,cursor,options){
   // Transport supplies authenticated replacement permission, never client payload.
   const out=this.#observe(this.#adapter.connect(socket,id,cursor,options));
   if(this.#phase==='ended')return [this.#snapshot(socket,id),...out];
   for(const e of out)if(e.frame.type==='connection_replaced')this.#sockets.delete(e.socket);
   this.#sockets.set(socket,id);
   if(out.some(e=>e.frame.type==='battle_start'))return [...out,...this.snapshots()];
   return this.#phase==='started'?[...out,this.#snapshot(socket,id)]:out;
  }
  disconnect(socket){const out=this.#adapter.disconnect(socket);this.#sockets.delete(socket);return out;}
  receive(socket,message){const out=this.#observe(this.#adapter.receive(socket,message));return [...out,...(out.some(e=>e.frame.type==='battle_start')?this.snapshots():[])];}
  #shared(){
    // Primitive canonical view only: not a full simulation checkpoint.
    const units=this.#deploy.state().map(u=>({unitId:u.unitId,seat:u.seat,team:u.team,heroType:u.heroType,lane:u.lane,x:u.x,hp:u.hp,maxHp:u.maxHp,level:u.level,cd:u.cd??0,windEnd:u._af290WindEnd??0,target:u._afTgt?.unitId??null,slotBit:u._afM01SlotBit??null})).sort((a,b)=>a.unitId.localeCompare(b.unitId));
    return {tick:this.#tick,sequence:this.#sequence,units,objective:structuredClone(this.#last?.objective??this.#field.objectiveState()),result:this.#result&&{...this.#result}};
  }
  #snapshot(socket,id){const shared=this.#shared();return {socket,frame:{type:'pilot_snapshot',roomId:shared.objective.roomId,seat:this.#users.indexOf(id)+1,shared,fingerprint:crypto.createHash('sha256').update(JSON.stringify(shared)).digest('hex'),own:this.#resources.state(id)}};}
  snapshots(){if(!['started','ended'].includes(this.#phase))return [];return [...this.#sockets].map(([socket,id])=>this.#snapshot(socket,id));}
  tick(){if(this.#phase!=='started')throw Error('not_started');this.#last=this.#deploy.advanceField(this.#field);this.#tick++;
   let winner=this.#last.objective.result,reason='control_target';if(!winner&&this.#tick>=MAX_TICKS){winner=this.#field.timeout();this.#last.objective=this.#field.objectiveState();reason='time_limit';}
   let out=[];if(winner){this.#result={winner,reason};this.#phase='ended';out=this.#adapter.finish(this.#result);}return [...this.snapshots(),...out];
  }
  phase(){return this.#phase;}
 }
 return {Session,ids,MAX_TICKS};
}
module.exports={loadSession};
