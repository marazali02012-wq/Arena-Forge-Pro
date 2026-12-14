'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const b=fs.readFileSync(0),base=sha(b);a.equal(base,'b3194a830b75adcec63711c798ef180892caf83aa3f2db382384efd8ed0b0245');
const cut=(x,y)=>{const i=b.indexOf(x),j=b.indexOf(y,i+x.length);a(i>=0&&j>i,x);return b.subarray(i,j).toString();};
function fun(n){const s='function '+n+'(',i=b.indexOf(s),e=b.indexOf('\n',i);a(i>=0,n);const line=b.subarray(i,e).toString();return line.split('{').length===line.split('}').length?line:cut(s,'\n}')+'\n}';}
const pairs=[
 ["  const m53Owner=f.card==='afn_kiragi_dokuyucusu'&&name==='fx_storm_bind'?afM53PostImpactOwners.get(f):null;","  const m49Root=f.card===afM49Kind&&name==='fx_storm_bind'?afM49RootGlyphs.get(f):null;\n  if(m49Root?._afp177CaptiveBy)return;\n  const m53Owner=f.card==='afn_kiragi_dokuyucusu'&&name==='fx_storm_bind'?afM53PostImpactOwners.get(f):null;"],
 ['let afM49Roots=new WeakMap();','let afM49Roots=new WeakMap();\nconst afM49RootGlyphs=new WeakMap();'],
 ["  if(!v||v.hp<=0)continue;\n  const z=afM49Roots.get(v);","  if(!v||v.hp<=0||v._afp177CaptiveBy)continue;\n  const z=afM49Roots.get(v);"],
 ["afM49Roots.set(v,{end:v._af264RootUntil});af285LibEmit(u,'fx_storm_bind',v.x,v.lane,.62,3,11,1.5);","afM49Roots.set(v,{end:v._af264RootUntil});const glyph=af285LibEmit(u,'fx_storm_bind',v.x,v.lane,.62,3,11,1.5);if(glyph)afM49RootGlyphs.set(glyph,v);"]
].map(([old,neo])=>({old,new:neo}));
const patch=(buf,list)=>{let i=0;const out=[];for(const q of [...list].sort((x,y)=>buf.indexOf(x.old)-buf.indexOf(y.old))){const k=buf.indexOf(q.old);a(k>=i&&k===buf.lastIndexOf(q.old),q.old);out.push(buf.subarray(i,k),Buffer.from(q.new));i=k+Buffer.byteLength(q.old);}out.push(buf.subarray(i));return Buffer.concat(out);};
const full=patch(b,pairs);a.equal(sha(patch(full,pairs.map(q=>({old:q.new,new:q.old})))),base);
const raw=[
 ...'af285Dir af285At af285Pos laneY laneX af285Foes af285Front af285Hittable af285ValidTarget afp179IsBuried af264Targetable af264Root af264Ready af285Pushable af285Bite afp177Release afp177Step af285LibEmit af285Later'.split(' ').map(fun),
 cut('const afM49Kind=','// V310 M50 sample'),
 cut('AF285_DEFS.afn_firtina_baglayici={','\n};')+'\n};',
 cut('AF285_VFX.chain_hop=function','\n};')+'\n};',
 cut('AF285_VFX.lib=function(f,p){','\n};')+'\n};',
 cut('function af285Emit(k','/* ---- yetenek akışı')
].join('\n');
a(raw.includes('if(d>0||root)w.f.x1=v.x;'));
const green=pairs.reduce((s,q)=>s.replace(q.old,q.new),raw);a.notEqual(green,raw);
const flush=cut('  for(let i=0;i<AF285_LATER.length;){','  const scan=');
const modes=['control','captured','early-release','expired-release','caster-dies','caster-dies-captured','held-before-hop','released-before-hop'];
function run(src,P){
 const {w,side,l,mode,low}=P,D=side==='ally'?1:-1,other=D===1?'enemy':'ally',X=x=>D===1?x:1-x;
 const u={uid:7,team:side,lane:l,x:X(.6),hp:100,atk:20,heroType:'afn_firtina_baglayici'};
 const first={uid:11,team:other,lane:l,x:X(.68),hp:14,maxHp:100};
 const t={uid:12,team:other,lane:l,x:X(.77),hp:120,maxHp:120};
 const captor={uid:20,team:side,lane:l,x:X(.718),hp:130,maxHp:130,atk:45,heroType:'afn_gece_yirticisi'};
 let calls=[],hits=[],errors=[],depth=0;
 const E={elapsed:1,W:w,H:360,units:[u,captor,first,t],af285Fx:[],af285FxSeq:0,af310DragonLayout:null,LOW_POWER_DEVICE:low,playing:true,
 AF_LANE_CENTERS:[.315,.5,.685],AF285_DEFS:{},AF285_CUE:{},AF285_VFX:{},AF285_LIBKEYS:['fx_storm_bind'],afM58Kind:'afn_gece_yirticisi',AF285_LATER:[],
 afA02VineVictims:new WeakMap(),afM43HolyOwners:new WeakMap(),afM14CounterOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),afM42ContactOwner:new WeakMap(),
 afM53PostImpactOwners:new WeakMap(),afM51HealFxOwner:new WeakMap(),afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),
 af320PxFor:()=>40,af264Hidden:()=>false,af264Buried:()=>false,af285Lite:()=>low,af264Fx(){},af330Uid:z=>z.uid,
 af264OnHit(){},afM58Hit(){},afM58Hold(){},burst(){},unitAttackRange:()=>.10,
 af285FxFrame:(...z)=>calls.push(['atlas',...z]),af285Stat(){},af291EffectSource:null,af291Observe:(_u,f)=>f(),
 af285Dmg(s,t,n){const d=Math.min(t.hp,n);t.hp-=d;hits.push([s.uid,t.uid,d]);return d;},
 af285ChainImg:()=>({ready:true}),AF285_CHAIN_META:{left:.1,right:.9,ground:.8,fw:100,fh:100},
 af327Zig:(...v)=>calls.push(['zig',...v]),
 ctx:{save(){depth++;},restore(){depth--;},beginPath(){},moveTo(){},lineTo(){},closePath(){},fill(){calls.push(['poly']);},translate(){},scale(){},drawImage(...v){calls.push(['chain',...v.slice(1)]);}},
 console:{warn:(...v)=>errors.push(v)}};
 const A=vm.runInNewContext(src+'\n({D:AF285_DEFS.afn_firtina_baglayici,af285Bite,afp177Step,af285NetFx,af285ApplyNetFx,afM49RootDraw,afM49FX,flush(){'+flush+'},draw(f){if(!f)return;const p=(elapsed-f.t0)/f.life;if(p>=0&&p<=1)AF285_VFX[f.k](f,p);}})',E);
 const plan=A.D.plan(u);a.equal(plan.t,first);const c={...plan,lane:l};
 A.D.onCast(u,c);E.elapsed=1.14;A.D.impact(u,c);a.equal(first.hp,0);a.equal(E.AF285_LATER.length,1);
 const hop=E.af285Fx.filter(f=>f.k==='chain_hop')[1];a(hop);
 if(mode.startsWith('caster-dies')){u.hp=0;E.units=E.units.filter(z=>z!==u);}
 if(mode.endsWith('before-hop')){
  E.elapsed=1.16;A.af285Bite(captor,t);a.equal(t._afp177CaptiveBy,captor);
  if(mode==='released-before-hop'){E.elapsed=1.20;captor.hp=0;A.afp177Step(0);a(!t._afp177CaptiveBy);}
 }
 E.elapsed=E.AF285_LATER[0].t;A.flush();a.equal(errors.length,0);
 const got=mode!=='held-before-hop';a.equal(!!A.afM49FX.get(hop).confirmed,got);
 a.equal(!!t._af264RootUntil,got);a.equal(hits.filter(z=>z[0]===7).length,got?2:1);
 const glyph=E.af285Fx.find(f=>f.k==='lib');a.equal(!!glyph,got);const deadline=t._af264RootUntil;
 const picture=()=>{calls=[];const roots=JSON.parse(JSON.stringify(A.afM49RootDraw()));const procedural=calls.length;calls=[];A.draw(glyph);const stamp=calls.slice();calls=[];A.draw(hop);a(!depth);return {roots,procedural,stamp,chain:calls.slice()};};
 E.elapsed+=.02;const before=picture();a.equal(before.roots.length,Number(got));a.equal(before.stamp.length,Number(got));a.equal(before.chain.some(x=>x[0]==='chain'),got);
 const targeted=['captured','early-release','expired-release','caster-dies-captured'].includes(mode);
 if(targeted){A.af285Bite(captor,t);a.equal(t._afp177CaptiveBy,captor);}
 const after=picture(),wire=JSON.parse(JSON.stringify(A.af285NetFx())),q=E.af285Fx;
 A.af285ApplyNetFx(wire);calls=[];A.draw(E.af285Fx.find(f=>f.k==='lib'));const peer=calls.slice();E.af285Fx=q;
 if(mode.endsWith('release')){E.elapsed=mode==='early-release'?1.44:deadline+.03;captor.hp=0;A.afp177Step(0);a(!t._afp177CaptiveBy);}
 const late=picture();a.equal(t._af264RootUntil,deadline);return {before,after,wire,peer,late,hits,deadline,hp:t.hp,x:t.x,captive:t._afp177CaptiveBy?.uid};
}
let rows=0,fixed=0,neg=0;
for(const w of [740,800])for(const side of ['ally','enemy'])for(const l of [0,1,2])for(const low of [true,false])for(const mode of modes){
 const P={w,side,l,mode,low},S=run(raw,P),G=run(green,P);
 a.deepEqual({...S,after:null,late:null},{...G,after:null,late:null});
 a.deepEqual(S.after.chain,G.after.chain);a.deepEqual(S.late.chain,G.late.chain);
 if(['captured','early-release','expired-release','caster-dies-captured'].includes(mode)){
  a.equal(S.after.roots.length,1);a.equal(S.after.procedural,12);a.equal(S.after.stamp.length,1);
  a.equal(G.after.roots.length+G.after.stamp.length+G.after.procedural,0);
  if(mode.endsWith('release')){a.deepEqual(S.late,G.late);a.equal(G.late.roots.length,mode==='early-release'?1:0);a.equal(G.late.stamp.length,mode==='early-release'?1:0);}fixed++;
 }else{a.deepEqual(S,G);neg++;}
 rows++;
}
const out={base,sha:sha(full),rollback:base,delta:full.length-b.length,rows,fixed,neg,scope:'Actual first/second hop scheduler, root acceptance, actual M58 capture/release, exact local root/atlas/chain renderers, payload parity. Mock Canvas, damage receipts, and battle clock; no natural match or physical Android.'};
console.log(JSON.stringify(process.argv.includes('--recipe')?{changes:pairs,...out}:out,null,2));
