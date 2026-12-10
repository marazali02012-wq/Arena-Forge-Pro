'use strict';
// QA-only M01 pilot. Real source motion, windup, hit and boss pulse damage.
// Scheduler, base stats, incoming modifiers, passives and portal combat are not production logic.
const fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto'),a=require('node:assert/strict');
const {loadObjective}=require('./colossus-objective.cjs');
const PIN='6857567ac26df82a1c6f702b8430fa7173b737277eb9ee34a62a05185966dc1c';
function loadField(path){
 const raw=fs.readFileSync(path);a.equal(crypto.createHash('sha256').update(raw).digest('hex'),PIN);const s=raw.toString('utf8');
 function cut(x,y){const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j);}
 const fn=n=>cut('function '+n+'(','\n}')+'\n}';const one=n=>s.match(new RegExp('function '+n+'\\([^\\n]+'))[0];
 const src=[cut('const AF290_ROLES=','function af290Matchup('),cut('const AF264 =','const AF264_PASSIVES ='),fn('af264Type'),one('afp179IsBuried'),one('af264Buried'),one('af264Rooted'),one('af264Hidden'),one('af264Targetable'),fn('af264Victims'),fn('af264RearAttack'),cut('const AF268_GUNS=','const AF264_COST='),fn('af334CanRetainRangeTarget'),fn('afp296FaceTo'),s.match(/const AFP296_FACE_DEADZONE\s*=\s*[^;]+;/)[0],one('unitAttackRange'),one('af378D').split(' /*')[0],cut('function af323IsShooter(','// v3.40.53: AF37 combat-role'),fn('requiredUnitGap'),fn('afHeroicSpecialClearance'),fn('afHeroicOrdinaryMelee'),fn('af310MeleeClearance'),fn('af34055CanCrowdPortal'),fn('af214CrowdSlotBit'),fn('moveUnitWithSpacing'),fn('af264Pierce'),fn('af323ApplyHit'),fn('af327DealDamage')].join('\n');
 const pre=`let elapsed=0,units=[],af378InLoop=false,af378F=1,gameMode='duel',events=[],matchStats={damage:0,unitDamage:{}};const window={};const af214MemberCount=()=>1;const afpGuildRun=()=>false;const af327Incoming=(u,t,d,k)=>d;const counterDamageMultiplier=()=>1;const af222HitSound=()=>{};const af264CombatEvent=(k,t,u,d,kind)=>events.push({unitId:t.unitId,attacker:u?.unitId??null,amount:d,kind});const af327OnHit=()=>{};const af317QuietMinion=()=>false;const addCombatText=()=>{};const af317MinionDamage=()=>{};const af273Signal=()=>{};const AFX={hit:()=>{}};const af263MarkCombatReaction=()=>{};const af327Text=()=>{};const afpGuildTrackDamage=()=>{};const laneX=x=>x,laneY=()=>0,af320ChestY=()=>0;const af327HealUnit=()=>{throw Error('not_supported')};const af267Rule=()=>false;`;
 const selectBody=cut('    const previousTarget=af303PortalHold','    // v3.40.33: close-combat');
 const select='function selectTarget(u,wasEngaged,attackRange){const af303PortalHold=false,af265IsSiege=false;let target=null,dist=Infinity;\n'+selectBody+'\nreturn {target,dist};}';
 const boot=new vm.Script(pre+'\n'+src+'\n'+select+'\n globalThis.api={setup:(u,t)=>{units=u;elapsed=t;events=[];},move:moveUnitWithSpacing,range:unitAttackRange,select:selectTarget,ready:af290BasicReady,cancel:af290CancelBasic,hit:af323ApplyHit,pulse:af327DealDamage,events:()=>structuredClone(events)};');
 const {Objective}=loadObjective(path);
 class FieldPilot{
  #c;#objective;#tick=0;
  constructor(roomId){this.#c=vm.createContext({structuredClone});boot.runInContext(this.#c);this.#objective=new Objective(roomId);}
  objectiveState(){return this.#objective.state();}
  timeout(){return this.#objective.timeout();}
  step(input){
   if(this.#objective.state().result)throw Error('ended');
   if(!Array.isArray(input)||input.length>36||input.some(u=>u.heroType!=='af37_kilicli_asker'||!Number.isInteger(u.seat)||u.seat<1||u.seat>4||u.team!==(u.seat<=2?'ally':'enemy')))throw Error('pilot_m01_only');
   const units=structuredClone(input),api=this.#c.api,now=++this.#tick*.04;api.setup(units,now);
   // Stable seat/order scheduler for the pilot, NOT the original complete tick.
   const ordered=units.slice().sort((x,y)=>x.seat-y.seat||x.unitId.localeCompare(y.unitId));
   for(const u of ordered){if(u.hp<=0)continue;u.cd=Math.max(0,(u.cd||0)-.04);const range=api.range(u);
    const wasEngaged=u._afEng===1;u._afEng=0;
    const {target:t,dist}=api.select(u,wasEngaged,range);
    if(t&&dist<=range+1e-6){u._afEng=1;u._afTgt=t;if(api.ready(u,t)){api.hit(u,t,u.atk);u.cd=u.attackPeriod;}}
    else{api.cancel(u);u._afTgt=t;const dir=t?Math.sign(t.x-u.x):(u.team==='ally'?1:-1);if(!t)u.facingDir=dir;const before=u.x;api.move(u,dir*Math.abs(u.speed)*.04);u._afCrowdWait=Math.abs(u.x-before)<1e-8?(u._afCrowdWait||0)+.04:0;}
   }
   const objective=this.#objective.advance(units.filter(u=>u.hp>0));
   for(const e of objective.events){if(e.kind==='pulse_damage'){const t=units.find(u=>u.unitId===e.unitId);if(t)api.pulse(t,e.amount,{team:e.sourceTeam==='A'?'ally':'enemy',kind:'spell',text:false});}}
   const dead=units.filter(u=>u.hp<=0).map(u=>u.unitId),events=api.events();const alive=units.filter(u=>u.hp>0);
   // Remove dead target references so they cannot keep dead units alive in subsequent steps.
   for(const u of alive){if(u._afTgt?.hp<=0)u._afTgt=null;if(u._af290Target?.hp<=0)api.cancel(u);}
   return {units:alive,dead,events,objective:objective.state};
  }
 }
 return {FieldPilot};
}
module.exports={loadField};
