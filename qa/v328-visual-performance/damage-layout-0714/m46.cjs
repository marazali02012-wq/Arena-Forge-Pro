'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]);
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const S=raw.toString('utf8'), id='af37_zehirci';
function frag(start,end){const i=S.indexOf(start),j=S.indexOf(end,i+start.length);a(i>=0&&j>i);return S.slice(i,j);}
const render=frag('AF285_VFX.lib=function(f,p){','\n};')+'\n};';
const near='units.find(v=>v&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.012&&v.hp>0)';
const guard='const flaskImpact=f.card===\'af37_zehirci\'&&name===\'fx_poison_flask\'&&from===3&&to===11;';
a.equal(render.split(guard).length,2);a.equal(render.split(near).length,2);
const fast=render.replace(guard,'').replace('const t=holyImpact?',guard+'\n  const t=holyImpact?').replace(near,'(flaskImpact?null:'+near+')');
const mutant=render.replace('flaskImpact?(followFlask?af285Pos(victim):c):','');
const exec=[
 ['function af285Dir(u)','function af285Allies(u,'],
 ['function af264Hidden(u)','function af264Victims('],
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
 const {team,lane,scenario,order,width,boss}=opt;
 const foe=team==='ally'?'enemy':'ally',d=team==='ally'?1:-1,spot=.5+d*.13;
 const mk=(uid,team,x,lane,hp)=>({uid,team,x,lane,hp,maxHp:100,heroType:'test',_vis:{x:x*width+uid/71,y:110+uid*3,px:29+uid}});
 const u={...mk(1,team,.5,lane,100),heroType:id,atk:50};
 const decoy=mk(2,team,spot-d*.003,lane,100),t=mk(3,foe,spot,lane,100),t2=mk(4,foe,spot+d*.008,lane,100),far=mk(5,foe,.5+d*.29,lane,100),cross=mk(6,foe,spot,lane+1,100);
 t.isBoss=boss;t2.isBoss=boss;const mob=Array.from({length:21},(_,i)=>mk(10+i,i%2?foe:team,.1+i*.008,(lane+1)%3,100));
 const units=order?[decoy,...mob,t2,t,far,cross,u]:[...mob,t,cross,decoy,u,far,t2];
 const records=[],draws=[],errors=[];let scans=0;const find=units.find;units.find=function(...o){scans++;return find.call(this,...o);};
 const E={
  AF285_DEFS:{},AF285_VFX:{},AF264:{assassin:'stealth',earth:'earth'},af264Type:u=>u.heroType,afp179IsBuried:u=>!!u._buried,
  af285Fx:[],af285FxSeq:0,af291EffectSource:null,af310RamLabelOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),
  afA02VineVictims:new WeakMap(),afM53PostImpactOwners:new WeakMap(),afM43HolyOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),
  AF285_LIBKEYS:['fx_poison_flask'],AF285_WIND:1,AF285_CAST:2,AF285_IDLE:0,LOW_POWER_DEVICE:false,elapsed:1,units,
  laneX:x=>x*width,laneY:(l,x)=>130+l*50+x/90,af320PxFor:()=>40,
  matchStats:{damage:0,unitDamage:{},allyDamageTaken:0},
  af327Text(){},af330Uid:u=>u.uid,af285Stat(){},afpGuildTrackDamage(){},af264CombatEvent(){},af263MarkCombatReaction(){},
  af327Incoming:(from,target,amount,kind)=>{records.push(['incoming',from.uid,target.uid,amount,kind]);return amount;},
  af327AddDot:(target,n,life,key,team,card,owner)=>{records.push(['dot',owner.uid,target.uid,n,life,key,team,card]);target.dots={poison:{n,life}};},
  af222Ok:()=>false,console:{warn:(...msg)=>errors.push(msg)},
  af285FxFrame:(...values)=>draws.push(values)
 };
 const api=vm.runInNewContext(exec+'\n'+(mode==='fast'?fast:mode==='mutant'?mutant:render)+'\n({def:AF285_DEFS.af37_zehirci,af285Begin,af285BeginCast,af285Impact,af285Pos,af285At,draw:AF285_VFX.lib})',E);
 const plan=api.def.plan(u);a.equal(plan.t,t);
 api.af285Begin(u,api.def,plan);let victim=t,expected=true;
 if(scenario.startsWith('retarget')){if(scenario==='retarget-dead')t.hp=0;else if(scenario==='retarget-hidden')t._af285AirUntil=10;else t.lane=lane+1;victim=t2;}
 E.elapsed=1.31;api.af285BeginCast(u,api.def);const c=u._af285C;
 a.equal(c.t,victim);const bolt=E.af285Fx.find(f=>f.k==='ability_bolt');
 a.equal(bolt.x1,victim.x);a.equal(bolt.lane,lane);a.equal(bolt.team,team);
 if(scenario==='caster-lane-teleport'){u.lane=lane+1;u.x=.5-d*.4;}
 if(scenario==='caster-same-lane-teleport'){u.x=.5-d*.4;expected=false;}
 if(scenario==='target-lane-teleport'){victim.lane=lane+1;expected=false;}
 if(scenario==='target-immune'){victim.immuneUntil=10;expected=false;}
 if(scenario==='target-captive'){victim._afp177CaptiveBy=u;expected=false;}
 if(scenario==='target-friendly-switch'){victim.team=team;expected=false;}
 if(scenario==='target-lethal')victim.hp=10;
 const before=victim.hp;
 E.elapsed=1.71;api.af285Impact(u,api.def,c);api.af285Impact(u,api.def,c);
 a.equal(errors.length,0, String(errors[0]?.[2]||errors[0]?.[1]||""));a.equal(victim.hp,expected?Math.max(0,before-23):before);a.equal(decoy.hp,100);
 a.equal(records.filter(r=>r[0]==='incoming').length,Number(expected));
 a.equal(records.filter(r=>r[0]==='dot').length,Number(expected&&victim.hp>0));
 if(expected)a.deepEqual(records[0],['incoming',u.uid,victim.uid,23,'af285Magic']);
 const findFX=E.af285Fx.filter(f=>f.k==='lib');a.equal(findFX.length,Number(expected&&victim.hp>0));
 if(findFX.length){
  const f=findFX[0];a.equal(f.team,team);a.equal(f.life,.62);a.equal(f.x0,victim.x);a.equal(E.afM46FlaskOwners.get(f),victim);
  a.deepEqual(records[1],['dot',u.uid,victim.uid,2.7,boss?1.8:3,'poison',team,id]);
  const point=api.af285At(f.lane,f.x0);const view=()=>api.af285Pos(victim);
  if(scenario==='post-sublocal-move'){victim.x+=.009*d;victim._vis.x+=.009*d*width;}
  if(scenario==='post-near-threshold'){victim.x+=.0119*d;victim._vis.x+=.0119*d*width;}
  if(scenario==='post-far-threshold'){victim.x+=.0121*d;victim._vis.x+=.0121*d*width;}
  if(scenario==='post-death')victim.hp=0;
  if(scenario==='post-lane-change')victim.lane=lane+1;
  if(scenario==='post-team-change')victim.team=team;
  if(scenario==='post-remove')units.splice(units.indexOf(victim),1);
  if(scenario==='post-hidden-no-vis'){victim._af285AirUntil=10;victim._vis=null;}
  if(scenario==='post-hidden-stale-vis')victim._af285AirUntil=10;
  const fallback=['post-far-threshold','post-death','post-lane-change','post-team-change','post-remove'].includes(scenario);
  const expectedPoint=fallback?point:view();
  for(const [p,frame] of [[0,3],[.5,7],[.9999,11]]){api.draw(f,p);const [fx,k,x,y,px,alpha,flip]=draws.at(-1);a.equal(k,frame);a.equal(fx,'fx_poison_flask');a.equal(flip,team==='enemy');a.equal(alpha,1);
    if(mode!=='mutant'){a.equal(x,expectedPoint.x);a.equal(y,expectedPoint.y+2);a(Math.abs(px-expectedPoint.px*1.3)<1e-10);}
  }
  const copy={...f};api.draw(copy,.5); // lost local owner (e.g. local clone), ground only
  if(mode!=='mutant'){a.equal(draws.at(-1)[2],point.x);a.equal(draws.at(-1)[3],point.y+2);}
 }
 return {records,draws,scans,states:[victim.uid,victim.hp,decoy.hp],bolt:[bolt.x1,bolt.team,bolt.lane],fx:findFX.map(f=>[f.x0,f.a,f.b,f.life])};
}
const scenarios=['stock','retarget-dead','retarget-hidden','retarget-lane','caster-lane-teleport','caster-same-lane-teleport','target-lane-teleport','target-immune','target-captive','target-friendly-switch','target-lethal','post-sublocal-move','post-near-threshold','post-far-threshold','post-death','post-lane-change','post-team-change','post-remove','post-hidden-no-vis','post-hidden-stale-vis'];
let cases=0,decoyWrong=0,stockScans=0,fastScans=0,draws=0;
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const order of [false,true])for(const width of [740,800])for(const boss of [false,true])for(const scenario of scenarios){
 const P={team,lane,order,width,scenario,boss};
 const stock=run('stock',P),test=run('fast',P);stockScans+=stock.scans;fastScans+=test.scans;draws+=stock.draws.length;
 a.deepEqual({...stock,scans:0},{...test,scans:0});
 if(scenario==='stock'&&order){const broken=run('mutant',P);if(broken.draws[0][2]!==stock.draws[0][2])decoyWrong++;}
 cases++;
}
a.equal(fastScans,0);a(stockScans>0);a(decoyWrong>0);
console.log(JSON.stringify({cases,draws,stockScans,fastScans,decoyWrong,base:sha(raw),renderSource:sha(render),branchVariant:sha(fast),scope:'exact source VM; damage dispatch real; incoming, DOT scheduling and renderer output stubbed/traced; two explicitly scripted teams and crowd cases; no actual match, raster, online or remote actions'},null,2));
