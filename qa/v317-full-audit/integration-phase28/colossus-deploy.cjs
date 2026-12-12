'use strict';
// QA deployment bridge: actual source placement/spawn with injected trusted stats.
// Passive/equipment callbacks are deliberately disabled; no combat tick or production wiring.
const fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto'),a=require('node:assert/strict');
function loadDeployment(path){
 const b=fs.readFileSync(path);a.equal(crypto.createHash('sha256').update(b).digest('hex'),'6857567ac26df82a1c6f702b8430fa7173b737277eb9ee34a62a05185966dc1c');
 const s=b.toString('utf8');const ids=JSON.parse(s.match(/const AF59_SELECTED_IDS=Object.freeze\((\[[^\]]+\])\);/)[1]);
 const cut=(x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j)};
 const fn=x=>cut('function '+x+'(','\n}').concat('\n}');
 const src=cut('const AF214_SQUADS=','const HEROIC_PORTAL_HP=')+cut('const AF290_ROLES=','function af290BasicReady')+
 ['af350FormationProfile','af265DeployLimit','requiredUnitGap','af350EmergencyAllyDeploymentX','findHeroicDeploymentX','spawnSelectedHero'].map(fn).join('\n');
 const program=new vm.Script(src+'\nconst squad=af214Squad(type),n=af214MemberCount(type);let ok=false;if(af331CombatUnitCount()+n<=MAX_UNITS){if(squad){const xs=af214SquadPlacement(type,lane,x,"ally");if(xs&&xs.length===n){af214SpawnSquad(type,"ally",lane,xs,stats,stats.level);ok=true;}}else ok=spawnSelectedHero(type,lane,x);} result=ok?units.slice(initial):null;');
 const roles=new vm.Script(cut('const AF214_SQUADS=','function af214SquadLabel')+cut('const AF290_ROLES=','function af290Unit')+'\nresult=Object.fromEntries(Object.entries(AF290_CARDS).map(([k,v])=>[k,{role:v.role,count:v.count,delivery:v.delivery}]))');
 const meta={};roles.runInNewContext(meta);const cards=JSON.parse(JSON.stringify(meta.result));a(ids.every(k=>cards[k]));
 function plan({units,type,seat,lane,x,stats,elapsed=0,seed=1}){
  if(!Number.isSafeInteger(seed)||seed<1||seed>0xffffffff||!ids.includes(type)||!Number.isInteger(seat)||seat<1||seat>4||!Number.isInteger(lane)||lane<0||lane>2||!Number.isFinite(x)||x<0||x>1||!stats||!['hp','atk','speed','mass','power','period','level'].every(k=>Number.isFinite(stats[k])&&stats[k]>0))return null;
  const flip=seat>2,swap=t=>t==='ally'?'enemy':'ally';const local=structuredClone(units).map(u=>flip?{...u,x:1-u.x,team:swap(u.team)}:u);let seq=0;
  const c={units:local,initial:local.length,type,lane,x,stats,elapsed,af330Seed:seed,MAX_UNITS:36,gameMode:'duel',window:{},HERO_INFO:Object.fromEntries(ids.map(k=>[k,{}])),af351CombatRole:k=>['tank','giant','giant_area','heavy'].includes(cards[k].role)?'tank':['fast','assassin'].includes(cards[k].role)?'fast':'balanced',AF320_RANGED:new Set(ids.filter(k=>cards[k].delivery!=='melee')),heroStats:()=>stats,af331CombatUnitCount:()=>local.filter(u=>u.hp>0&&!u.isBarrier).length,af330Uid:()=>++seq,af264Start:()=>{},af332OnAllySpawn:()=>{},afp179IsBuried:()=>false,af264Buried:()=>false,af264Hidden:()=>false,AF264:{earth:'afn_toprak_yarici'},W:740,H:360};
  program.runInNewContext(c);if(!c.result)return null;return JSON.parse(JSON.stringify(c.result.map(u=>u._afM01SlotBit===0||u._afM01SlotBit===1?{...u,_afM01SlotBit:u._afM01SlotBit}:u))).map(u=>({...u,seat,team:flip?'enemy':'ally',x:flip?1-u.x:u.x,speed:flip?-u.speed:u.speed,facingDir:flip?-1:1}));
 }
 class Deployment{
  #units=[];#seq=0;#seat;
  constructor({userIds,resources,statsFor,seed=1}){a(userIds.length===4&&new Set(userIds).size===4);a.equal(typeof statsFor,'function');a(Number.isSafeInteger(seed)&&seed>=1&&seed<=0xffffffff);this.seed=seed;this.#seat=new Map(userIds.map((id,i)=>[id,i+1]));this.resources=resources;this.statsFor=statsFor;}
  state(){return structuredClone(this.#units);}
  // Trusted QA engine only; never exposed as a client command.
  advanceField(field){const out=field.step(this.state());this.#units=structuredClone(out.units);this.resources.tick();return structuredClone(out);}
  play(id,req){const seat=this.#seat.get(id);if(!seat||req?.type!=='play'||!Number.isSafeInteger(req.cardId)||!Number.isInteger(req.lane)||req.lane<0||req.lane>2||!Number.isFinite(req.x)||req.x<0||req.x>1||req.deployMode==='behind-enemy')return null;
   const r=this.resources.state(id),card=r.hand.find(c=>c.id===req.cardId);if(!card||r.gold<card.cost)return null;
   const batch=plan({units:this.#units,type:card.type,seat,lane:req.lane,x:req.x,stats:this.statsFor(id,card.type),elapsed:r.elapsed,seed:this.seed});if(!batch)return null;
   // Stage the complete group before spending. No field mutation on rejected play.
   const spent=this.resources.play(id,req);if(!spent)return null;const units=batch.map((u,i)=>({...u,unitId:'spawn-'+(this.#seq+1)+'-'+i,_af290Group:u._af214GroupMember?'spawn-'+(this.#seq+1):undefined}));this.#seq++;this.#units.push(...units);return {...spent,units:structuredClone(units)};
  }
 }
 return {ids,cards,plan,Deployment};
}
module.exports={loadDeployment};
