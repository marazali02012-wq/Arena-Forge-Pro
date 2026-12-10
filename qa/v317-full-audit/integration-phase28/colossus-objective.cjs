'use strict';
// Isolated objective bridge, not the full battle engine. Units and ticks must come from a trusted simulation.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),assert=require('node:assert/strict');
const PIN='6857567ac26df82a1c6f702b8430fa7173b737277eb9ee34a62a05185966dc1c';
function loadObjective(path){
 const b=fs.readFileSync(path);assert.equal(crypto.createHash('sha256').update(b).digest('hex'),PIN);const s=b.toString('utf8');
 function cut(a,z){const i=s.indexOf(a),j=s.indexOf(z,i+a.length);assert(i>=0&&j>i&&s.indexOf(a,i+1)<0,a);return s.slice(i,j);}
 const src=cut('function newColossusState(){',' function initColossusContext(')+cut(' function colossusStep(){',' const tickWithColossus=tick;');
 const boot=new vm.Script(src+'\nwindow.__AFPColossusState=newColossusState();');const step=new vm.Script('colossusStep()');
 class Objective {
  #c;#tick=0;#end=null;#events=[];#id;
  constructor(roomId){if(typeof roomId!=='string'||!roomId)throw Error('invalid_room');this.#id=roomId;const self=this;this.#c=vm.createContext({window:{},elapsed:0,units:[],playing:true,gameMode:'duel',onlineCtx:()=>({modeId:'colossus',authority:true}),clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),showBattleEvent:()=>self.#events.push({kind:'reset'}),af327DealDamage:(u,amount,opts)=>self.#events.push({kind:'pulse_damage',unitId:u.unitId,amount,sourceTeam:opts.team==='ally'?'A':'B'}),endGame:(win)=>{self.#end=win===null?'draw':win?'A':'B';self.#c.playing=false;}});boot.runInContext(this.#c);}
  state(){const s=JSON.parse(JSON.stringify(this.#c.window.__AFPColossusState));return {roomId:this.#id,tick:this.#tick,hp:s.hp,maxHp:s.maxHp,control:s.control,owner:s.owner==='ally'?'A':s.owner==='enemy'?'B':null,x:s.x,score:{A:s.score.ally,B:s.score.enemy},pulse:s.pulse,phase:s.phase,contested:s.contested,result:this.#end};}
  // Canonical team state comes from the authoritative engine, not remote clients.
  advance(units){if(this.#end)throw Error('ended');if(!Array.isArray(units)||units.length>36)throw Error('invalid_units');const seen=new Set();const trusted=units.map(u=>{if(!u||typeof u.unitId!=='string'||!u.unitId||seen.has(u.unitId)||!Number.isInteger(u.seat)||u.seat<1||u.seat>4||!Number.isFinite(u.hp)||u.hp<0||!Number.isFinite(u.mass)||u.mass<=0||!Number.isFinite(u.x)||u.x<0||u.x>1||!Number.isInteger(u.lane)||u.lane<0||u.lane>2)throw Error('invalid_unit');seen.add(u.unitId);return {unitId:u.unitId,team:u.seat<=2?'ally':'enemy',hp:u.hp,mass:u.mass,x:u.x,lane:u.lane,isBarrier:!!u.isBarrier,isCommander:!!u.isCommander};});
   this.#events=[];this.#c.units=trusted;this.#c.elapsed=++this.#tick*.04;step.runInContext(this.#c);return {state:this.state(),events:structuredClone(this.#events)};}
  // Existing timeout rule: compare control scores; portal HP is irrelevant.
  timeout(){if(this.#end)return this.#end;const s=this.state();this.#end=s.score.A===s.score.B?'draw':s.score.A>s.score.B?'A':'B';this.#c.playing=false;return this.#end;}
  view(seat){if(!Number.isInteger(seat)||seat<1||seat>4)throw Error('invalid_seat');const s=this.state(),flip=seat>2;return {...s,x:flip?1-s.x:s.x,control:flip?-s.control:s.control,owner:s.owner===null?null:(s.owner===(flip?'B':'A')?'ally':'enemy'),score:{ally:s.score[flip?'B':'A'],enemy:s.score[flip?'A':'B']}};}
 }
 return {Objective,sourceHash:PIN};
}
module.exports={loadObjective};
