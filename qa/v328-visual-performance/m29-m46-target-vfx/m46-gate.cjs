'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(0);
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a(['9ece550909d808eb384f1a69159a5e9f3a4762a40163720a0f38e4257f88bab8','a865dcc751e25a2bd225c55efa2f5c33de96c5ff139676360d1b3e5c9f9c31c2'].includes(sha(raw)));
const S=raw.toString('utf8'), id='af37_zehirci';
function frag(start,end){const i=S.indexOf(start),j=S.indexOf(end,i+start.length);a(i>=0&&j>i);return S.slice(i,j);}
const render=frag('AF285_VFX.lib=function(f,p){','\n};')+'\n};';
const old="const followFlask=victim&&victim.team!==f.team&&victim.lane===f.lane&&victim.hp>0&&Math.abs(victim.x-f.x0)<.012&&units.includes(victim);";
const now=old.slice(0,-1)+"&&!victim._afp177CaptiveBy&&!(victim._afp177CaptiveUntil>elapsed)&&!afp179IsBuried(victim)&&!af264Buried(victim)&&!(playing&&victim.team==='enemy'&&af264Hidden(victim));";
a.equal(render.split(old).length,2);const fast=render.replace(old,now);
const exec=[
 ['function af285Dir(u)','function af285Allies(u,'],
 ['function af264Hidden(u)','function af264Victims('],
 ['function af327Text(u','function af327AuraFrom('],
 ['function af285Dmg(u','function af285Stun('],
 ['function af327DealDamage(tgt','function af264HealAmount('],
 ['function af285Emit(k','function af285NetFx('],
 ['function af285Begin(u','function af285Drop(u'],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['function af291Effect(source,target,kind)', '/* ---- görsel olay kuyruğu'],
 ['function af285Bolt(u','AF285_VFX.ability_bolt='],
 ['function af285LibEmit(u','const afM53PostImpactOwners'],
 ['AF285_DEFS.af37_zehirci={','AF285_DEFS.afn_alize_bicakli={']
].map(([x,y])=>frag(x,y)).join('\n');
function run(mode,opt){
 const {team,lane,scenario,width,boss}=opt;
 const foe=team==='ally'?'enemy':'ally',d=team==='ally'?1:-1,spot=.5+d*.13;
 const mk=(uid,team,x,lane,hp)=>({uid,team,x,lane,hp,maxHp:100,heroType:'test',_vis:{x:x*width+uid/71,y:110+uid*3,px:29+uid}});
 const u={...mk(1,team,.5,lane,100),heroType:id,atk:50};
 const t=mk(3,foe,spot,lane,100);t.isBoss=boss;const units=[u,t];
 const records=[],draws=[],errors=[],labels=[];
 const E={
  playing:true,afM14CounterOwners:new WeakMap(),afM42ContactOwner:new WeakMap(),afM51HealFxOwner:new WeakMap(),
  AF285_DEFS:{},AF285_VFX:{},AF264:{assassin:'stealth',earth:'earth'},af264Type:u=>u.heroType,afp179IsBuried:u=>!!u._buried,
  af285Fx:[],af285FxSeq:0,af291EffectSource:null,af310RamLabelOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),
  afA02VineVictims:new WeakMap(),afM53PostImpactOwners:new WeakMap(),afM43HolyOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),
  AF285_LIBKEYS:['fx_poison_flask'],AF285_WIND:1,AF285_CAST:2,AF285_IDLE:0,LOW_POWER_DEVICE:false,elapsed:1,units,
  laneX:x=>x*width,laneY:(l,x)=>130+l*50+x/90,af320PxFor:()=>40,
  matchStats:{damage:0,unitDamage:{},allyDamageTaken:0},
  af317QuietMinion:u=>!u.isBoss,af317MinionDamage:(u,...q)=>labels.push([u.uid,...q]),addCombatText:(...q)=>labels.push([null,...q]),af330Uid:u=>u.uid,af285Stat(){},afpGuildTrackDamage(){},af264CombatEvent(){},af263MarkCombatReaction(){},
  af327Incoming:(from,target,amount,kind)=>{records.push(['incoming',from.uid,target.uid,amount,kind]);return amount;},
  af327AddDot:(target,n,life,key,team,card,owner)=>{records.push(['dot',owner.uid,target.uid,n,life,key,team,card]);target.dots={poison:{n,life}};},
  af222Ok:()=>false,console:{warn:(...msg)=>errors.push(msg)},
  af285FxFrame:(...values)=>draws.push(values)
 };
 const api=vm.runInNewContext(exec+'\n'+(mode==='fast'?fast:render)+'\n({def:AF285_DEFS.af37_zehirci,af285Begin,af285BeginCast,af285Impact,af285Pos,af285At,draw:AF285_VFX.lib})',E);
 const plan=api.def.plan(u);a.equal(plan.t,t);
 api.af285Begin(u,api.def,plan);
 E.elapsed=1.31;api.af285BeginCast(u,api.def);const c=u._af285C;
 E.elapsed=1.71;api.af285Impact(u,api.def,c);api.af285Impact(u,api.def,c);
 a.equal(errors.length,0,String(errors[0]));a.equal(t.hp,77);a.equal(labels.length,1);a.equal(labels[0][3],'-23');
 const f=E.af285Fx.find(f=>f.k==='lib');
 a(f);a.equal(f.life,.62);a.equal(E.afM46FlaskOwners.get(f),t);
 t.x+=.009*d;t._vis.x+=.009*d*width;
 const anchor=api.af285At(f.lane,f.x0);
 const scenarios={
  visible:()=>{}, offLane:()=>{t.lane=(lane+1)%3;t._vis.y+=70;},
  far:()=>{t.x+=.03*d;t._vis.x+=.03*d*width;}, death:()=>{t.hp=0;}, absent:()=>units.pop(),
  airborne:()=>{t._af285AirUntil=5;if(foe==='enemy')t._vis=null;},
  tunnel:()=>{t._af285TunnelUntil=5;t._vis=null;},
  buried179:()=>{t._buried=true;t._vis=null;},
  captive:()=>{t._afp177CaptiveBy=u;t._vis=null;}, captiveTail:()=>{t._afp177CaptiveUntil=5;t._vis=null;}
 };
 scenarios[scenario]();
 const regularGround=['offLane','far','death','absent'].includes(scenario);
 const obscured=['tunnel','buried179','captive','captiveTail'].includes(scenario)||(scenario==='airborne'&&foe==='enemy');
 const dest=regularGround||(mode==='fast'&&obscured)?anchor:api.af285Pos(t);
 for(const [p,frame] of [[0,3],[.5,7],[.9999,11]]){api.draw(f,p);const [fx,k,x,y,px,alpha,flip]=draws.at(-1);
   a.equal(k,frame);a.equal(fx,'fx_poison_flask');a.equal(flip,team==='enemy');a.equal(alpha,1);a.equal(x,dest.x);a.equal(y,dest.y+2);
 }
  const copy={...f};api.draw(copy,.5); // lost local owner (e.g. local clone), ground only

 a.equal(draws.at(-1)[2],anchor.x);a.equal(draws.at(-1)[3],anchor.y+2);
 return {records,labels,draws,state:[t.hp,t.x,t.lane],fx:[f.x0,f.a,f.b,f.life]};
}
let cases=0,adjusted=0,unchanged=0;
const inputs=['visible','offLane','far','death','absent','airborne','tunnel','buried179','captive','captiveTail'];
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const boss of [false,true])for(const scenario of inputs){
 const p={team,lane,width,boss,scenario},stock=run('stock',p),fix=run('fast',p);
 for(const k of ['records','labels','state','fx'])a.equal(JSON.stringify(stock[k]),JSON.stringify(fix[k]));
 for(let i=0;i<4;i++)if(JSON.stringify(stock.draws[i])!==JSON.stringify(fix.draws[i]))adjusted++;else unchanged++;
 cases++;
}
console.log(JSON.stringify({cases,adjusted,unchanged,base:sha(raw),render:sha(render),candidate:sha(fast),old,new:now},null,2));
