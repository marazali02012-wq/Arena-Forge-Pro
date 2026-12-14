'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const b=fs.readFileSync(0),base=sha(b);a.equal(base,require('../v328-1406-composed/compose-result.json').candidate);
const cut=(x,y)=>{const i=b.indexOf(x),j=b.indexOf(y,i+x.length);a(i>=0&&j>i,x);return b.subarray(i,j).toString();};
function fun(n){const s='function '+n+'(',i=b.indexOf(s),e=b.indexOf('\n',i);a(i>=0,n);const line=b.subarray(i,e).toString();return line.split('{').length===line.split('}').length?line:cut(s,'\n}')+'\n}';}
const old="  const followShadow=shadowOwner&&shadowOwner.team!==f.team";
const neo="  if(shadowOwner?._afp177CaptiveBy)return;\n"+old;
const k=b.indexOf(old);a(k>=0&&k===b.lastIndexOf(old));const n=Buffer.from(neo),o=Buffer.from(old);
const full=Buffer.concat([b.subarray(0,k),n,b.subarray(k+o.length)]);a.equal(sha(Buffer.concat([full.subarray(0,k),o,full.subarray(k+n.length)])),base);
const owner=cut('const shadowOwner=','  const counter=f.card=');a(owner.includes('afM42ContactOwner.get(f)'));a(owner.includes('af285Hittable(shadowOwner)'));
const raw=[
 ...'af285Dir af285At af285Pos laneY laneX af285Foes af285Front af285Hittable af285ValidTarget afp179IsBuried af264Targetable af285Pushable af285Bite afp177Release afp177Step af285LibEmit af285Dmg af327Incoming af327DealDamage af327Timed'.split(' ').map(fun),
 cut('const afM42ContactOwner=','AF285_CUE.void_gather='),
 cut('AF285_VFX.lib=function(f,p){','\n};')+'\n};',
 cut('function af285Emit(k','/* ---- yetenek akışı')
].join('\n');
const green=raw.replace(old,neo);a.notEqual(raw,green);
const modes=['control','shield','dodge','immune','captured','early-release','expired-release','other-captive','already-captured'];
function run(code,P){
 const {w,side,l,mode,low}=P,D=side==='ally'?1:-1,other=D===1?'enemy':'ally',X=x=>D===1?x:1-x;
 const u={uid:7,team:side,lane:l,x:X(.72),hp:100,atk:80,heroType:'af37_golge_buyucusu'};
 const t={uid:11,team:other,lane:l,x:X(.90),hp:120,maxHp:120,atk:50,attackPeriod:1};
 const captor={uid:20,team:side,lane:l,x:X(.85),hp:130,maxHp:130,atk:45,heroType:'afn_gece_yirticisi'};
 const decoy={uid:23,team:other,lane:l,x:X(.902),hp:110,maxHp:110,atk:5,attackPeriod:1};
 let calls=[],texts=[],receipts=[];
 const E={elapsed:1,W:w,H:360,units:[u,captor,t,decoy],af285Fx:[],af285FxSeq:0,af310DragonLayout:null,LOW_POWER_DEVICE:low,playing:true,
 AF_LANE_CENTERS:[.315,.5,.685],AF285_DEFS:{},AF285_CUE:{},AF285_VFX:{},AF285_LIBKEYS:['fx_shadow_strike'],afM58Kind:'afn_gece_yirticisi',
 afA02VineVictims:new WeakMap(),afM43HolyOwners:new WeakMap(),afM14CounterOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),
 afM53PostImpactOwners:new WeakMap(),afM51HealFxOwner:new WeakMap(),afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),
 af320PxFor:()=>40,af264Hidden:()=>false,af264Buried:()=>false,af264Ready:()=>true,af285Lite:()=>low,af264Fx(){},af330Uid:z=>z.uid,
 afM58Hit(){},afM58Hold(){},burst(){},unitAttackRange:()=>.22,af330Rand:()=>0,
 af285FxFrame:(...z)=>calls.push(z),af285Stat(){},af291Effect(){},af291EffectSource:null,
 af327Pas:()=>null,af287Answer:()=>false,af267Run:(_k,_t,_u,d)=>d,af290Unit:()=>null,af327AuraFrom:()=>0,af264Pierce:()=>0,af264Armor:()=>0,
 af285CounterDamage:(_a,_b,d)=>d,af285CoverDamage:(_a,_b,d)=>d,af285FrostDamage:(_a,_b,d)=>d,af264IceHit:(_a,_b,d)=>d,
 af263MarkDefense(){},af263MarkCombatReaction(){},af222Badge(){},afpGuildTrackDamage(){},af264CombatEvent:(...z)=>receipts.push([z[0],z[1].uid,z[2]?.uid,z[3],z[4]]),
 af327Text:(t,s)=>texts.push([t.uid,s]),matchStats:{damage:0,allyDamageTaken:0,unitDamage:{}}};
 const A=vm.runInNewContext(code+'\n({D:AF285_DEFS.af37_golge_buyucusu,af285Bite,afp177Step,af285NetFx,af285ApplyNetFx,af327Incoming,draw(f){const p=(elapsed-f.t0)/f.life;if(p>=0&&p<=1)AF285_VFX.lib(f,p);}})',E);
 const plan=A.D.plan(u);a.equal(plan.t,t);
 if(mode==='already-captured')A.af285Bite(captor,t);
 if(mode==='shield'){t.absorb=80;t.absorbUntil=9;}
 if(mode==='dodge'){t.dodgeUntil=8;t.dodgeBuff=1;a.equal(A.af327Incoming(u,t,5,'hit'),-1);a(texts.some(x=>x[1]==='KAÇTI'));}
 if(mode==='immune')t.immuneUntil=8;
 A.D.onCast(u,plan);E.elapsed=1.36;A.D.impact(u,{...plan,lane:l});
 const fx=E.af285Fx.find(f=>f.k==='lib'&&f.card===u.heroType);
 a.equal(!!fx,!['immune','already-captured'].includes(mode));
 if(mode==='shield'){a.equal(t.hp,120);a.equal(t.absorb,24);a.equal(t.tslow,1.3);a.equal(t.vuln,.12);}
 if(mode==='dodge')a.equal(t.hp,64);
 const panel=f=>{calls=[];if(f)A.draw(f);return calls.slice();};
 E.elapsed=1.41;const before=panel(fx);
 if(['captured','early-release','expired-release'].includes(mode)){A.af285Bite(captor,t);a.equal(t._afp177CaptiveBy,captor);}
 if(mode==='other-captive')A.af285Bite(captor,decoy);
 const after=panel(fx),wire=JSON.parse(JSON.stringify(A.af285NetFx())),q=E.af285Fx;
 A.af285ApplyNetFx(wire);const peer=panel(E.af285Fx.find(f=>f.k==='lib'&&f.card===u.heroType));E.af285Fx=q;
 if(mode.endsWith('release')){E.elapsed=mode==='early-release'?1.51:1.861;captor.hp=0;A.afp177Step(0);a(!t._afp177CaptiveBy);}
 const late=panel(fx);
 return {before,after,wire,peer,late,texts,receipts,hp:t.hp,slow:t.tslowUntil,vuln:t.vulnUntil,shield:t.absorb,captive:t._afp177CaptiveBy?.uid,x:t.x};
}
let rows=0,fixed=0,neg=0;
for(const w of [740,800])for(const side of ['ally','enemy'])for(const l of [0,1,2])for(const low of [true,false])for(const mode of modes){
 const P={w,l,low,side,mode},S=run(raw,P),G=run(green,P);
 const hidden=['captured','early-release','expired-release'].includes(mode);
 a.deepEqual({...S,after:null,late:null},{...G,after:null,late:null});
 if(hidden){a.equal(S.before.length,1);a.equal(S.after.length,1);a.equal(G.after.length,0);a.equal(G.late.length,mode==='early-release'?1:0);if(mode.endsWith('release'))a.deepEqual(S.late,G.late);fixed++;}
 else{a.deepEqual(S,G);neg++;}
 rows++;
}
const out={base,sha:sha(full),rollback:base,delta:full.length-b.length,rows,fixed,neg,scope:'Real M42 hit/guard/timed receipt and real M58 capture/release; neutral unrelated combat hooks, scripted clock/placement, mocked atlas. Wire/ownerless parity; no Android/full match.'};
console.log(JSON.stringify(process.argv.includes('--recipe')?{old,new:neo,...out}:out,null,2));
