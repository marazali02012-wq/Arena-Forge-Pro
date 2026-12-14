'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const b=fs.readFileSync(0),base=sha(b);a.equal(base,'428a859faf92c3f42215a08f39f65d92d642e643381e201e518c2542981aa171');
const cut=(x,y)=>{const i=b.indexOf(x),j=b.indexOf(y,i+x.length);a(i>=0&&j>i,x);return b.subarray(i,j).toString();};
const changes=[
 ["afM47VineSproutOwners.set(f,c);","afM47VineSproutOwners.set(f,{caster:u,cast:c});"],
 ["  const c=afM47VineSproutOwners.get(f),u=c?.t;","  const owner=afM47VineSproutOwners.get(f),c=owner?.cast,u=c?.t;\n  if(owner&&(!(owner.caster.hp>0)||owner.caster._af285C!==c||!units.includes(owner.caster)))return;"]
].map(([old,n])=>({old,new:n}));
const exact=[
 ['function af285Dir(u)','function af285Death('],['function af264Hidden(u)','function af264Victims('],
 ['function af285Emit(k','/* ---- yetenek akışı'],['function af285Begin(u,def,plan){','function af285ResetBattleEffects(){'],
 ['function af285Step(dt){','/* ---- gövde pozu'],['function laneY(l,x){','function poly('],
 ['function af285Pos(u){','function af285Unit(uid'],['const afM47VineSproutOwners=','/* ---------- 2. BUZ ŞÖVALYESİ']
].map(z=>cut(...z)).join('\n');
const dispatch=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
a(!cut('(function(){const n=function(){};for(const k of ["glow", "ring", "burst", "wave"','\n/* G06:').includes('"vine_sprout"'));
const patch=(buf,list)=>{let i=0;const out=[];for(const q of list){const k=buf.indexOf(q.old);a(k>=i&&k===buf.lastIndexOf(q.old));out.push(buf.subarray(i,k),Buffer.from(q.new));i=k+Buffer.byteLength(q.old);}out.push(buf.subarray(i));return Buffer.concat(out);};
const full=patch(b,changes);a.equal(sha(patch(full,changes.map(q=>({old:q.new,new:q.old})))),base);
const green=changes.reduce((s,x)=>s.replace(x.old,x.new),exact),kind='af37_orman_ruhu';
const modes=['stun','dead','removed','valid','no-target','retarget','other stunned'];
function run(src,P){
 const {l,w,side,low,mode}=P,X=x=>side==='enemy'?1-x:x,next=(l+1)%3;
 const draw=[],heals=[],events=[],errors=[],stack=[];
 const mk=(uid,heroType,lane,x,hp)=>({uid,heroType,team:side,lane,x:X(x),hp,maxHp:100});
 const u=mk(1,kind,l,.092,100),v=mk(2,'wounded',l,.047,30),alt=mk(3,'wounded',l,.14,40);
 const u2=mk(4,kind,next,.11,100),v2=mk(5,'wounded',next,.06,36),units=[u,v,alt,u2,v2];
 const E={units,elapsed:1,W:w,H:360,playing:true,af310DragonLayout:null,AF_LANE_CENTERS:[.315,.5,.685],
 AF285_DEFS:{},AF285_VFX:{},AF285_CUE:{},AF285_IDLE:0,AF285_WIND:1,AF285_CAST:2,AF285_REC:3,AF285_LATER:[],af285Scan:0,
 af285Fx:[],af285FxSeq:0,afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),afM47Current:new WeakMap(),LOW_POWER_DEVICE:low,
 AF264:{assassin:'stealth',earth:'earth'},af264Type:x=>x.heroType,afp179IsBuried:()=>false,af320PxFor:()=>41,
 af285Stat:(...v)=>events.push(v),af222Ok:()=>false,af285Sim:()=>true,af285PoolStep(){},af285PullStep(){},af285ClockStep(){},af291Observe:(_u,f)=>f(),
 af285Def:u=>E.AF285_DEFS[u.heroType],af285Phase(u,s,d){u._af285S=s;u._af285A=E.elapsed;u._af285B=E.elapsed+d;},
 afM47Heal(t,n,u){t.hp+=n;heals.push([u.uid,t.uid,n]);},af327Timed(){},af264Slow(){},capture:(...v)=>draw.push(v),
 ctx:{save(){stack.push(1);},restore(){a(stack.pop());}},console:{warn:(...v)=>errors.push(v)}};
 const A=vm.runInNewContext(src+'\naf285VineDraw=capture;\n({D:AF285_DEFS.af37_orman_ruhu,af285Begin,af285Step,af285NetFx,af285ApplyNetFx,draw(){'+dispatch.replace('catch(e){}','catch(e){throw e;}')+'}})',E),D=A.D;
 A.af285Step(.01);a.equal(D.plan(u).t,v);a.equal(D.plan(u2).t,v2);A.af285Begin(u,D,D.plan(u));A.af285Begin(u2,D,D.plan(u2));
 const paint=()=>{draw.length=0;A.draw();a(!stack.length);return JSON.parse(JSON.stringify(draw));};
 const before=paint();a.equal(before.length,2);a(Math.abs(before[0][0]-(w*.08+w*.84*v.x))<1e-8);
 if(mode==='stun')u.stunUntil=4;
 if(mode==='dead')u.hp=0;
 if(mode==='removed')units.splice(units.indexOf(u),1);
 if(mode==='no-target'){v.hp=0;alt.hp=0;}
 if(mode==='retarget')v.hp=0;
 if(mode==='other stunned')u2.stunUntil=4;
 E.elapsed=1.501;A.af285Step(.02);
 const after=paint(),wire=JSON.parse(JSON.stringify(A.af285NetFx()));
 a.equal(wire.filter(f=>f.k==='vine_sprout').length,2);
 if(['stun','dead','no-target'].includes(mode))a.equal(u._af285C,null);
 const q=E.af285Fx;A.af285ApplyNetFx(JSON.parse(JSON.stringify(wire)));const peer=paint();a.equal(peer.length,2);E.af285Fx=q;
 E.elapsed=1.724;A.af285Step(.02);a.equal(errors.length,0);a.equal(paint().length,0);
 return {before,after,wire,peer,heals,hp:[v.hp,alt.hp,v2.hp],events};
}
let rows=0,fixed=0,neg=0;
for(const l of [0,1,2])for(const w of [740,800])for(const side of ['ally','enemy'])for(const low of [true,false])for(const mode of modes){
 const P={l,w,side,low,mode},S=run(exact,P),G=run(green,P);a.deepEqual({...S,after:null},{...G,after:null});
 if(['stun','dead','removed','no-target','other stunned'].includes(mode)){
  a.equal(S.after.length,2,'Stock RED must show stale sprite');a.deepEqual(G.after,[S.after[mode==='other stunned'?0:1]]);
  a.equal(G.heals.length,1);fixed++;
 }else{a.deepEqual(S.after,G.after);a.equal(G.heals.length,2);if(mode==='retarget')a.deepEqual(G.heals[0],[1,3,4]);neg++;}
 rows++;
}
const result={base,sha:sha(full),rollback:base,bytes:full.length-b.length,rows,fixed,neg,scope:'Actual scheduler, local cue renderer/dispatcher and mirrored payload. Mock Canvas, scripted geometry/clocks, stub heal receipt; no phone/full match. Only local stale preparations suppressed.'};
console.log(JSON.stringify(process.argv.includes('--recipe')?{changes,...result}:result,null,2));
