'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const S=raw.toString('utf8'),id='af37_orman_ruhu';
function cut(x,y){const i=S.indexOf(x),j=S.indexOf(y,i+x.length);a(i>=0&&j>i);return S.slice(i,j);}
const def=cut('AF285_DEFS.af37_orman_ruhu={','AF285_CUE.forest_call=');
const cue=cut('AF285_VFX.vine_sprout=function','/* ---------- 2. BUZ ŞÖVALYESİ');
const ownWind='const afM47VineSproutOwners=new WeakMap();\n'+def.replace("onWind(u,c){af285Emit('vine_sprout',u,{x0:c.x,life:this.wind+this.cast});}","onWind(u,c){const f=af285Emit('vine_sprout',u,{x0:c.x,life:this.wind+this.cast});if(f)afM47VineSproutOwners.set(f,c);}");
const ownCue=cue.replace("const t=units.find(v=>v&&v.team===f.team&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.02&&v.hp>0);",`const c=afM47VineSproutOwners.get(f),u=c?.t;
  const t=c?(u&&u.team===f.team&&u.lane===c.lane&&af285Hittable(u)&&units.includes(u)?u:null):units.find(v=>v&&v.team===f.team&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.02&&v.hp>0);`);
a.notEqual(def,ownWind);a.notEqual(cue,ownCue);
const exact=[
 ['function af285Dir(u)','function af285Death('],
 ['function af264Hidden(u)','function af264Victims('],
 ['function af264HealAmount(u','/* Tek saldırı aralığı'],
 ['const afM47HotOwner','function af327AddDot('],
 ['function af285Emit(k','function af285NetFx('],
 ['function af285Begin(u','function af285Drop(u'],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['function af291Effect(source,target,kind)', '/* ---- görsel olay kuyruğu']
].map(x=>cut(...x)).join('\n');
const queued=cut('if(af378Heals.length){for(const q of af378Heals.splice(0))','  if(af378Pushes.length)');
function fixture(o,variant){
 const {team,lane,width,scenario}=o, foe=team==='ally'?'enemy':'ally',d=team==='ally'?1:-1;
 const mk=(uid,t,x,hp)=>({uid,team:t,x,lane,hp,maxHp:100,heroType:'other',_vis:{x:x*width+uid/37,y:120+uid*8,px:31+uid}});
 const U={...mk(1,team,.5,100),heroType:id};
 const target=mk(2,team,.5+d*.062,49),other=mk(3,team,.5+d*.058,50),decoy=mk(4,foe,.5+d*.061,23);
 const units=[decoy,other,U,target,...Array.from({length:12},(_,i)=>({...mk(10+i,i%2?team:foe,.30+i*.004,95),lane:(lane+1)%3}))];
 const draw=[],texts=[],errors=[],slow=[];
 const E={units,elapsed:1,AF285_WIND:1,AF285_CAST:2,AF285_IDLE:0,AF285_DEFS:{},AF285_VFX:{},AF285_CUE:{},AF264:{assassin:'stealth',earth:'earth',poison:'af37_zehirci'},
 af264Type:u=>u.heroType,afp179IsBuried:u=>!!u._buried,af285Fx:[],af285FxSeq:0,af291EffectSource:null,af310RamLabelOwners:new WeakMap(),
 LOW_POWER_DEVICE:false,af378InLoop:false,af378Heals:[],matchStats:{},af285Stat(){},af330Uid:u=>u.uid,af222Ok:()=>false,afM51Commit(){},
 af327Text:(u,text,color)=>texts.push([u.uid,text,color]),af263MarkCombatReaction(){},af264Slow:(v,dur,gate)=>{slow.push([v.uid,dur,gate]);v.slowUntil=E.elapsed+dur;},
 laneX:x=>x*width,laneY:(l,x)=>120+l*55+x/90,af320PxFor:()=>40,af285VineDraw:(...args)=>draw.push(args),console:{warn:(...args)=>errors.push(args)}};
 const api=vm.runInNewContext(exact+'\n'+(variant?ownWind:def)+'\n'+(variant?ownCue:cue)+`\n({a:AF285_DEFS.af37_orman_ruhu,af285Begin,af285BeginCast,af285Impact,af327Timed,af327HealUnit,afM47HotTick,afM47Heal,afM47Current,af285At,af285Pos,sprout:AF285_VFX.vine_sprout,heal:AF285_CUE.vine_heal, flush(){${queued}}})`,E);
 const cfg=api.a;
 // Exact ordinary heal receipt: not a vine cast, so generic heal text only.
 if(scenario==='foreign-normal')api.af327HealUnit(other,1,U);
 a.equal(other._af285VineCastFlashAt,undefined);
 let victim=target;
 const plan=cfg.plan(U);a.equal(plan.t,target);
 api.af285Begin(U,cfg,plan);const f=E.af285Fx.find(x=>x.k==='vine_sprout'), c=U._af285C;
 a.equal(f.life,.72);a.equal(f.team,team);
 function sprout(tag,expected,copy=false){api.sprout(copy?{...f}:f,.33);const cmd=draw.at(-1);a.deepEqual(cmd.slice(3),[1,.95]); if(variant&&!copy)a.deepEqual(cmd.slice(0,3),[expected.x,expected.y,expected.px]);return [tag,cmd[0],cmd[1],cmd[2]];}
 const X=[sprout('wind',api.af285Pos(target))];
 if(scenario==='retarget-dead'){target.hp=0;victim=other;}
 if(scenario==='retarget-lane'){target.lane=(lane+1)%3;victim=other;}
 if(scenario==='retarget-removed'){units.splice(units.indexOf(target),1);victim=other;}
 if(scenario.startsWith('retarget')){other.x=.5+d*.108;other._vis.x=other.x*width+other.uid/37;}
 E.elapsed=1.5;api.af285BeginCast(U,cfg);a.equal(c.t,victim);
 X.push(sprout('cast',api.af285Pos(victim)));
 X.push(sprout('ownerless-copy',api.af285At(f.lane,f.x0),true)); // no network; detached local object
 if(scenario==='poisoned')victim.dots={poison:{key:'af37_zehirci',until:8}};
 if(scenario==='blocked-captive')victim._afp177CaptiveBy=decoy;
 if(scenario==='foreign-stronghot')api.af327Timed(victim,'hot','hotUntil',10,5,false);
 if(scenario==='foreign-equalhot')api.af327Timed(victim,'hot','hotUntil',16/3,5,false);
 const oldHp=victim.hp;
 E.elapsed=1.72;E.af378InLoop=scenario==='queued'||scenario==='queued-stale'||scenario==='queued-expired-render';
 api.af285Impact(U,cfg,c);api.af285Impact(U,cfg,c);
 a.equal(errors.length,0,String(errors[0]?.[2]||''));
 if(E.af378InLoop)a.equal(victim.hp,oldHp);
 if(scenario==='queued-stale')api.afM47Current.set(victim,{otherCast:true});
 if(scenario==='queued-expired-render')E.elapsed=5;
 E.af378InLoop=false;api.flush();
 const immediate=scenario==='blocked-captive'?0:scenario==='poisoned'?2.8:4;
 a(Math.abs(victim.hp-(oldHp+immediate))<1e-9);
 a.equal(decoy.hp,23);
 const oldFlash=victim._af285VineCastFlashAt, healedAfter=E.matchStats[team==='ally'?'allyHealed':'enemyHealed'];
 if(scenario==='queued-stale'||scenario==='blocked-captive')a.equal(oldFlash,-9);else if(scenario!=='queued-expired-render')a.equal(oldFlash,1.72);
 api.heal(victim);const nowFrame=draw.at(-1)[3];
 if(scenario==='queued-expired-render')a(nowFrame>=12&&nowFrame<=15);
 else if(immediate&&scenario!=='queued-stale')a(nowFrame>=8&&nowFrame<=11);
 else a(nowFrame>=4&&nowFrame<=7);
 if(scenario!=='queued-expired-render'){
   E.elapsed=2.15;api.afM47HotTick(victim,.5);api.heal(victim);const tickFrame=draw.at(-1)[3];
   if(['foreign-stronghot','foreign-equalhot','queued-stale','blocked-captive'].includes(scenario)){a(tickFrame>=4&&tickFrame<=7);}
   else a(tickFrame>=8&&tickFrame<=11);
 }
 return {X,healing:{hp:victim.hp,receipt:texts,recipient:victim.uid,hot:victim.hot,until:victim.hotUntil,slow,stat:E.matchStats,oldFlash,nowFrame,healedAfter,
   afterDraw:draw.slice(3)}, friend1:target.hp,friend2:other.hp};
}
const scenarios=['normal','foreign-normal','retarget-dead','retarget-lane','retarget-removed','poisoned','blocked-captive','foreign-stronghot','foreign-equalhot','queued','queued-stale','queued-expired-render'];
let cases=0,wrongWind=0,retargetChanged=0;
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const scenario of scenarios){
 const o={team,lane,width,scenario},r=fixture(o,false),p=fixture(o,true);
 a.deepEqual(r.healing,p.healing);a.deepEqual(r.X[2],p.X[2]);a.equal(r.friend1,p.friend1);a.equal(r.friend2,p.friend2);
 if(r.X[0][1]!==p.X[0][1])wrongWind++;
 if(scenario.startsWith('retarget')&&r.X[1][1]!==p.X[1][1])retargetChanged++;cases++;
}
a.equal(wrongWind,cases);a.equal(retargetChanged,36);
console.log(JSON.stringify({cases,wrongWind,retargetChanged,baseline:sha(raw),candidateExactFragments:sha(ownWind+ownCue),scope:'Actual plan/retarget/heal/queue/cue source, Canvas draw endpoints traced, incoming VFX/sounds mocked; no browser, network, natural match or full Android proof'},null,2));
if(process.argv[3]){
 a.equal(S.split(def).length,2);a.equal(S.split(cue).length,2);
 const out=S.replace(def,()=>ownWind).replace(cue,()=>ownCue);
 a.equal(out.replace(ownCue,()=>cue).replace(ownWind,()=>def),S);
 fs.writeFileSync(process.argv[3],out,{flag:'wx'});
 console.error(JSON.stringify({fullCandidateSHA:sha(out),bytes:Buffer.byteLength(out),reverse:true}));
}
