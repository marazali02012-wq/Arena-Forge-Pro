'use strict';
// QA prototype: extract resource rules from the pinned private HTML, isolate one VM state per player.
// Not a sandbox for arbitrary source, not a combat engine, not a production authorization layer.
const fs=require('node:fs'), vm=require('node:vm'), crypto=require('node:crypto'), a=require('node:assert/strict');
const PIN='af196cb3808279c67ee2fc7ecacfeb3ed66e47580180dd2af197fa2dcd234832';
function loadRules(path){
 const raw=fs.readFileSync(path);a.equal(crypto.createHash('sha256').update(raw).digest('hex'),PIN);
 const s=raw.toString('utf8');
 function cut(x,y){const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j);}
 const ids=JSON.parse(s.match(/const AF59_SELECTED_IDS=Object.freeze\((\[[^\]]+\])\);/)[1]);
 const rarity=JSON.parse(s.match(/const AF273_RARITY=Object.freeze\((\{[^}]+\})\);/)[1]);
 a.equal(ids.length,59);a.equal(new Set(ids).size,59);a(ids.every(id=>rarity[id]));
 const timing=cut('AF333_TIMING={',' // v3.33:');
 const capStep=Number(s.match(/AF36_CAP_STEP=(\d+);/)[1]);a.equal(capStep,12);
 a(s.includes('AF333_TIMING.energy.capPerDraw=0;'));
 const source='const '+timing+'\nAF333_TIMING.energy.capPerDraw=0;\nconst MAX_BATTLE_ENERGY=AF333_TIMING.energy.capMax,ENERGY_REGEN_SECONDS=AF333_TIMING.energy.regenSec;\n'+
 cut('const AF290_ROLES=','function af290Unit')+cut('function energyCost(type)','const HERO_SPELLS=')+
 cut('function afDeckRarityKey','function afDeckFilterCopies')+cut('function af333HandSize','function af333MatchTiming')+
 cut('function af330SeedRng','function af330NewSeed')+cut('function buildBattleDeck','// v2.75: opt-in QA helper')+
 cut('function drawBattleCard','function renderBattleRoster')+
 'const AF36_CAP_STEP='+capStep+';\n'+cut('function af36CapSchedule','// v3.37.1')+
 'const '+cut('AF377_DOUBLE_MODES=','window.AFXDoubleEnergy=')+
 cut('function af334SideOf','// Kaynakta seviye sınırı');
 const resourceTick=new vm.Script('{\n'+cut('  const af377Rate=af377EnergyRate()','  if(enemyGoldClock>=energyInterval)')+'\nenergyCap=Math.max(energyCap,af36CapSchedule());\nwhile(af264AllyDraws.length&&af264AllyDraws[0]<=elapsed){af264AllyDraws.shift();drawBattleCard();}\n}');
 const boot=new vm.Script(source+'\nif(!afDeckCopiesValid(preparedDeckTypes))throw Error("copy_limit");af330SeedRng(seed);gold=AF333_TIMING.energy.start;energyCap=AF333_TIMING.energy.capStart;buildBattleDeck();');
 const read=new vm.Script('({gold,energyCap,elapsed,hand:battleHandSlots.map(id=>({id,type:battleCardMap[id].type,cost:af334CardCost(battleCardMap[id].type,"ally")})),queue:battleDeckQueue.slice(),discard:battleDiscardPile.slice(),drawAt:af264AllyDraws.slice(),costs:Object.fromEntries(PREP_HERO_TYPES.map(t=>[t,energyCost(t)]))})');
 const spend=new vm.Script(`(()=>{const card=battleCardMap[request.cardId];if(!card||!battleHandSlots.includes(request.cardId))return null;const cost=af334CardCost(card.type,'ally');if(gold<cost)return null;gold=Math.max(0,gold-cost);cycleBattleCard(request.cardId);return {type:'play',cardId:request.cardId,card:card.type,lane:request.lane,cost};})()`);
 class SeatResources{
  #states=new Map();#clock=0;
  constructor({mode}){if(!['duel','boss'].includes(mode))throw Error('invalid_mode');this.mode=mode;}
  setup(id,deck,owned,seed){
   if(typeof id!=='string'||!id||this.#states.has(id)||this.#states.size>=4)throw Error('invalid_seat');
   if(!Array.isArray(deck)||deck.length!==12||!(owned instanceof Set)||deck.some(t=>!ids.includes(t)||!owned.has(t)))throw Error('invalid_deck');
   if(!Number.isSafeInteger(seed)||seed<1||seed>0xffffffff)throw Error('invalid_seed');
   const c=vm.createContext({PREP_HERO_TYPES:ids.slice(),HERO_INFO:Object.fromEntries(ids.map(t=>[t,{rarity:rarity[t]}])),isUnlocked:t=>owned.has(t),af59PlayableReplacement:t=>ids.includes(t)?t:null,af214MemberCount:()=>1,AF264_COST:{},AF267_RULES:{},AF285_DEFS:{},preparedDeckTypes:deck.slice(),formation:[],battleCardMap:{},battleDeckQueue:[],battleHandSlots:[],battleDiscardPile:[],nextBattleCardId:1,battleDrawCount:0,af264AllyDraws:[],af330Seed:0,af330State:1,seed,gold:0,energyCap:0,energyLockTimer:0,goldClock:0,elapsed:0,dt:.04,playing:true,gameMode:this.mode,MATCH_DURATION:180,af327OTOn:false,af377Announced:false,showNotice:()=>{},updateBattleRosterLive:()=>{},af327S:{discount:0},af327E:{discount:0}});
   boot.runInContext(c);const v=read.runInContext(c);a.equal(v.hand.length+v.queue.length,12);a(ids.every(t=>Number.isInteger(v.costs[t])&&v.costs[t]>0));this.#states.set(id,c);return this.state(id);
  }
  state(id){const c=this.#states.get(id);if(!c)throw Error('unknown_seat');return JSON.parse(JSON.stringify(read.runInContext(c)));}
  // Trusted fixed simulation tick; cannot be called via player message.
  tick(){if(this.#states.size!==4)throw Error('not_ready');this.#clock++;for(const c of this.#states.values()){c.elapsed=this.#clock*.04;c.goldClock+=c.dt;resourceTick.runInContext(c);}}
  play(id,request){const c=this.#states.get(id);if(!c)throw Error('unknown_seat');if(this.#states.size!==4||!request||request.type!=='play'||!Number.isSafeInteger(request.cardId)||!Number.isInteger(request.lane)||request.lane<0||request.lane>2)return null;c.request={cardId:request.cardId,lane:request.lane};const v=spend.runInContext(c);return v&&JSON.parse(JSON.stringify(v));}
 }
 return {SeatResources,ids,rarity,source:PIN};
}
module.exports={loadRules};
