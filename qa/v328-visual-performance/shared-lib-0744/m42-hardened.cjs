'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const S=raw.toString('utf8'),id='af37_golge_buyucusu';
const ord=fs.readFileSync(process.argv[4],'utf8').trim().split('\n');a.equal(ord.length,59);a.equal(ord[41],'M42 '+id);
function cut(x,y){const i=S.indexOf(x),j=S.indexOf(y,i+x.length);a(i>=0&&j>i,x);return S.slice(i,j);}
const R='const AF59_SELECTED_IDS=Object.freeze(';
const roster=JSON.parse(cut(R,');').slice(R.length));a.equal(roster.length,59);a.equal(roster.indexOf(id)+1,16);
const def=cut('AF285_DEFS.af37_golge_buyucusu={','/* ---------- 4. GÖLGE SUİKASTÇI');
const render=cut('AF285_VFX.lib=function(f,p){','\n};')+'\n};';
const merged=fs.readFileSync(process.argv[3],'utf8');
a.equal(sha(merged),'924e8029da1518869bd8a2fb238b6d089d9c349220c15d0f15dc834c276f1508');
const iMerged=merged.indexOf('AF285_VFX.lib=function(f,p){');
const jMerged=merged.indexOf('\n};',iMerged);
a(iMerged>=0&&jMerged>iMerged);
const renderMerged=merged.slice(iMerged,jMerged+3);
const edits=[
 ['AF285_DEFS.af37_golge_buyucusu={','const afM42ContactOwner=new WeakMap();\nAF285_DEFS.af37_golge_buyucusu={'],
 ["    af285LibEmit(u,'fx_shadow_strike',t.x,t.lane,.5,9,11,1.3);","    const contact=af285LibEmit(u,'fx_shadow_strike',t.x,t.lane,.5,9,11,1.3);\n    if(contact)afM42ContactOwner.set(contact,t);"],
 ["  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):ground?c:(t?af285Pos(t):c);",
  "  const shadowOwner=f.card==='af37_golge_buyucusu'&&name==='fx_shadow_strike'&&from===9&&to===11?afM42ContactOwner.get(f):null;\n  const followShadow=shadowOwner&&shadowOwner.team!==f.team&&shadowOwner.lane===f.lane&&af285Hittable(shadowOwner)&&Math.abs(shadowOwner.x-f.x0)<.012&&units.includes(shadowOwner);\n  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):shadowOwner?(followShadow?af285Pos(shadowOwner):c):ground?c:(t?af285Pos(t):c);"]
];
function rewrite(s){for(const [x,y] of edits)if(s.includes(x)){a.equal(s.split(x).length,2);s=s.replace(x,()=>y);}return s;}
const exact=[
 ['function af285Dir(u)','function af285Allies(u,'],
 ['function af264Hidden(u)','function af264Victims('],
 ['function af285Dmg(u','function af285Stun('],
 ['function af327DealDamage(tgt','function af264HealAmount('],
 ['function af285Emit(k','/* ---- yetenek akışı'],
 ['function af285Begin(u','function af285Drop(u'],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['const afM47HotOwner','function af327AddDot('],
 ['function af285LibEmit(u','const afM53PostImpactOwners']
].map(z=>cut(...z)).join('\n');
const dispatch=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
function run(s,P){
 const {side,lane,width,test,front}=P,foe=side==='ally'?'enemy':'ally',X=x=>side==='ally'?x:1-x;
 const mk=(uid,team,x,atk=30,hp=100,l=lane)=>({uid,team,x:X(x),lane:l,atk,hp,maxHp:100,attackPeriod:1,heroType:'fixture',_vis:{x:X(x)*width+uid/7,y:130+l*50+4*uid,px:40+uid}});
 const caster={...mk(1,side,.30,80),heroType:id},target=mk(2,foe,.44,90),near=mk(3,foe,.442,80),friendly=mk(4,side,.438,130),cross=mk(5,foe,.439,200,100,(lane+1)%3);
 const units=front?[friendly,cross,near,target,caster]:[target,cross,near,friendly,caster];
 const calls=[],impact=[],texts=[],errors=[],blocks=[];let depth=0;
 const ctx={globalAlpha:1,save(){depth++;},restore(){depth--;},beginPath(){},arc(x,y,r){calls.push(['orb',x,y,r]);},fill(){}};
 const E={ctx,units,elapsed:1,
 AF285_DEFS:{},AF285_VFX:{},AF285_CUE:{},AF264:{assassin:'stealth',earth:'earth'},
 af264Type:u=>u.heroType,afp179IsBuried:u=>!!u._buried,
 af285Fx:[],af285FxSeq:0,af291EffectSource:null,af310RamLabelOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),afA09GlyphFX:new WeakMap(),
 afA02VineVictims:new WeakMap(),afM53PostImpactOwners:new WeakMap(),afM43HolyOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),
 AF285_LIBKEYS:['fx_shadow_strike'],AF285_WIND:1,AF285_CAST:2,AF285_IDLE:0,LOW_POWER_DEVICE:false,
 unitAttackRange:()=>.26, af291Observe:(source,f)=>f(),af291Effect(){},af285Stat(){},af222Ok:()=>false,
 laneX:x=>x*width,laneY:(l,x)=>130+l*50+x/90,af320PxFor:()=>40,
 matchStats:{damage:0,unitDamage:{},allyDamageTaken:0},afpGuildTrackDamage(){},af263MarkCombatReaction(){},af327Glow(){},
 af264CombatEvent:(k,t,u,n)=>impact.push([k,t.uid,u.uid,n]),
 af327Text:(t,text)=>texts.push([t.uid,text]),
 af327Incoming:(from,to,amt,kind)=>{blocks.push([from.uid,to.uid,amt,kind]);return test==='immune'||test==='absorbed'?0:amt;},
 af285FxFrame:(...q)=>calls.push(['lib',...q]),console:{warn:(...v)=>errors.push(v)}};
 const api=vm.runInNewContext(exact+'\n'+(s?rewrite(def)+'\n'+renderMerged:def+'\n'+render)+`
 ({a:AF285_DEFS.af37_golge_buyucusu,af285Begin,af285BeginCast,af285Impact,af285Pos,af285At,af285NetFx,af285ApplyNetFx, render(){${dispatch}}})`,E);
 const D=api.a, plan=D.plan(caster);a.equal(plan.t,target);
 api.af285Begin(caster,D,plan);
 if(test==='retarget'){target.hp=0;near.x=X(.47);near._vis.x=near.x*width+near.uid/7;friendly.x=X(.471);friendly._vis.x=friendly.x*width+friendly.uid/7;}
 E.elapsed=1.45;api.af285BeginCast(caster,D);
 const c=caster._af285C, victim=test==='retarget'?near:target;
 a.equal(c.t,victim);const orb=E.af285Fx.find(q=>q.k==='shadow_orb');a.equal(orb.x1,victim.x);a.equal(orb.lane,lane);
 const frame=t=>{E.elapsed=t;calls.length=0;api.render();a.equal(depth,0);return calls.map(v=>v.slice());};
 const projectile=frame(1.60);a(projectile.length===5);
 if(test==='immune')victim.immuneUntil=8;
 if(test==='target-crosslane')victim.lane=(lane+1)%3;
 if(test==='caster-crosslane')caster.lane=(lane+1)%3;
 if(test==='target-lethal')victim.hp=20;
 if(test==='target-barrier')victim.isBarrier=true;
 if(test==='target-boss')victim.isBoss=true;
 if(test==='stronger-status'){victim.tslow=1.55;victim.tslowUntil=6;victim.vuln=.20;victim.vulnUntil=6;}
 E.elapsed=1.81;api.af285Impact(caster,D,c);api.af285Impact(caster,D,c);a.equal(errors.length,0);
 const lib=E.af285Fx.find(q=>q.k==='lib'),emits=!['target-crosslane','immune'].includes(test);
 a.equal(!!lib,emits);a.equal(friendly.hp,100);a.equal(cross.hp,100);
 if(emits){a.equal(lib.lane,lane);a.equal(lib.x0,victim.x);a.equal(lib.team,side);a.equal(lib.life,.50);a.equal(lib.b,911);}
 const accepted=emits&&!['target-barrier','target-lethal'].includes(test);
 a.equal(victim.tslow, accepted?(test==='target-boss'?1.12:test==='stronger-status'?1.55:1.30):undefined);
 a.equal(victim.vuln,accepted?(test==='stronger-status'?.20:.12):undefined);
 if(test==='victim-moves-local'){victim.x=X(.446);victim._vis.x=victim.x*width+victim.uid/7;}
 if(test==='victim-moves-away'){victim.x=X(.49);victim._vis.x=victim.x*width+victim.uid/7;}
 if(test==='victim-postlane')victim.lane=(lane+1)%3;
 if(test==='victim-hidden'){victim._af285AirUntil=8;victim._vis=null;}
 if(test==='victim-removed')units.splice(units.indexOf(victim),1);
 const effect=frame(1.91).filter(v=>v[0]==='lib');
 a.equal(effect.length,Number(emits));
 if(emits&&s){
  const invalid=['target-lethal','victim-moves-away','victim-postlane','victim-hidden','victim-removed'].includes(test);
  const q=invalid?api.af285At(lib.lane,lib.x0):api.af285Pos(victim);
  const row=effect[0];a.equal(row[3],q.x);a.equal(row[4],q.y+2);a(Math.abs(row[5]-q.px*1.3)<1e-8);
 }
 const afterExpiry=frame(2.31001);a.equal(afterExpiry.length,0);
 const atNet=1.94;E.elapsed=atNet;const payload=JSON.stringify(api.af285NetFx());api.af285ApplyNetFx(JSON.parse(payload));
 const detached=frame(atNet);
 return {effect,projectile,payload,detached,afterExpiry,mechanics:JSON.stringify({hp:[caster,target,near,friendly,cross].map(v=>[v.uid,v.hp,v.tslow,v.tslowUntil,v.vuln,v.vulnUntil]),impact,texts,blocks,stats:E.matchStats})};
}
let cases=0,corrected=0,noNewDraw=0;
for(const side of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const front of [false,true])for(const test of ['normal','retarget','target-crosslane','caster-crosslane','immune','absorbed','target-lethal','target-barrier','target-boss','stronger-status','victim-moves-local','victim-moves-away','victim-postlane','victim-hidden','victim-removed']){
 const p={side,lane,width,front,test},x=run(false,p),y=run(true,p);
 for(const k of ['projectile','payload','detached','afterExpiry','mechanics'])a.deepEqual(x[k],y[k]);a.equal(x.effect.length,y.effect.length);
 if(JSON.stringify(x.effect)!==JSON.stringify(y.effect))corrected++;
 if(test==='normal'&&front){a.notEqual(x.effect[0][3],y.effect[0][3]);}
 noNewDraw++;cases++;
}
const loc=edits.map(([x,y])=>{const old=Buffer.from(x),p=raw.indexOf(old);a(p>=0);a.equal(raw.indexOf(old,p+1),-1);return {p,old,next:Buffer.from(y)};}).sort((a,b)=>a.p-b.p);
let cursor=0,pieces=[],rev=[];
for(const e of loc){a(e.p>=cursor);const mid=raw.subarray(cursor,e.p);pieces.push(mid,e.next);rev.push(mid,e.old);cursor=e.p+e.old.length;}
pieces.push(raw.subarray(cursor));rev.push(raw.subarray(cursor));
const variant=Buffer.concat(pieces),rollback=Buffer.concat(rev);a(rollback.equals(raw));
if(process.argv.includes('--write'))fs.writeFileSync('R4-M42-shadow-contact.html',variant,{flag:'wx',mode:0o600});
console.log(JSON.stringify({cases,corrected,noNewDraw,registry:{motion:42,activeIndex:16,id},base:sha(raw),candidate:sha(variant),rollback:sha(rollback),bytes:variant.length,
scope:'Exact active R4 source with local specified roster/clock; frame fates from mock Canvas and atlas emitter; damage resolver exact, incoming absorption/immune controlled; no browser/raster/online/push.'},null,2));
