'use strict';
// Exact R4 or M30/M31 pilot. Cache phase invalidation only; native visual/FPS gate still required.
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const pins=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','9f04864b7bc6006b0df2ef9d36c4a897a9253485fe2a56a96e89ef97641033c3'];
const raw=fs.readFileSync(process.argv[2]),hash=sha(raw);assert(pins.includes(hash),'unknown input');
const s=raw.toString();
function fn(name){const a='function '+name+'(';assert.equal(s.split(a).length,2);const i=s.indexOf(a),j=s.indexOf('\n}',i);assert(j>i);return s.slice(i,j+2);}
const orig=fn('af318SkinDraw'),begin=fn('af318SkinBegin');
const a1=' const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane;';
const b1=` // Refresh at discrete attack/ability edges; keep the existing bounded bake scheduler.
 const tauPhase=Number.isFinite(st?.tau)?(st.tau<0?1:2):0;
 const specialPhase=key._af285S|0,specialStart=specialPhase?(key._af285A||0):0;
 const grip=(st?.P?.bulkGrip?1:0)|(st?.P?.m03Grip?2:0);
 const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane||
   e.poseState!==st||e.tauPhase!==tauPhase||e.specialPhase!==specialPhase||
   e.specialStart!==specialStart||e.grip!==grip;`;
const a2='     e.phase=phase;e.side=side;e.planted=!!walking;';
const b2=a2+'\n     e.poseState=st;e.tauPhase=tauPhase;e.specialPhase=specialPhase;e.specialStart=specialStart;e.grip=grip;';
assert.equal(orig.split(a1).length,2);assert.equal(orig.split(a2).length,2);
const candidate=orig.replace(a1,b1).replace(a2,b2);assert.equal(candidate.replace(b2,a2).replace(b1,a1),orig);
function fixture(code){
 let now=100,paint=[],bakes=[],fail=false;
 const c={performance:{now:()=>now},diag:{},af318SkinCache:new WeakMap(),af318SkinMade:0,af318SkinBudgetStart:0,afSkinTurn:null,afSkinNext:null,afSkinWait:0,clamp:(v,a,b)=>Math.max(a,Math.min(v,b)),afSkinAnkle:()=>0,af318SkinBake:(K,M,V,cl,e)=>{bakes.push(M.id);return fail?null:{K,time:now,q:.5,x0:0,y0:0,canvas:{id:M.id,width:64,height:64}}},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(im){paint.push(im.id)}}};
 vm.createContext(c);vm.runInContext(begin+'\n'+code,c);
 const K={mesh:{},img:{complete:true},rig:{fL:[0,0],fR:[0,0]},Hs:128};
 function actor(){return {hp:100,lane:1,_afHits:0,_af321:{p:.1,wW:0,wA:0,hurt:0,lastT:0,tau:null,P:{}}};}
 function frame(t,actors){now=100+t;c.af318SkinBegin(actors);}
 function draw(u,id,t,V=[1,0,0,1,0,0]){u._af321.lastT=t/1000;const n=paint.length,b=bakes.length,handled=c.af318SkinDraw(c.ctx,K,{id},V,1,null,null,u,null);return {handled,paint:paint[n],baked:bakes.length-b};}
 return {c,actor,frame,draw,fail:()=>{fail=true},bakes};
}
const cases=[];let reproduced=0;
for(const [name,edge] of [
 ['normal-wind',u=>u._af321.tau=-.5],['normal-hit-without-counter',u=>u._af321.tau=.1],['special-wind',u=>{u._af285S=1;u._af285A=.017;}],['special-cast',u=>{u._af285S=2;u._af285A=.017;}],['special-recovery',u=>{u._af285S=3;u._af285A=.017;}],['bulk-grip',u=>u._af321.P.bulkGrip=[1]],['bow-grip',u=>u._af321.P.m03Grip=[1]],['state-reset',u=>u._af321={...u._af321,P:{}}]]){
 const a=fixture(orig),b=fixture(candidate),u=a.actor(),v=b.actor();
 for(const [f,x] of [[a,u],[b,v]]){f.frame(0,[x]);assert.deepEqual(f.draw(x,'base',0),{handled:true,paint:'base',baked:1});edge(x);f.frame(17,[x]);}
 const before=a.draw(u,'edge',17),after=b.draw(v,'edge',17);assert.equal(before.paint,'base');assert.equal(before.baked,0);reproduced++;assert.deepEqual(after,{handled:true,paint:'edge',baked:1});cases.push(name);
 b.frame(33,[v]);assert.deepEqual(b.draw(v,'same-phase',33),{handled:true,paint:'edge',baked:0});cases.push(name+'-no-extra-bake');
}
// Every phase transition, including exiting attack, is tested against the previously cached phase.
for(const [name,first,second] of [
 ['normal-hit',u=>u._af321.tau=-.1,u=>u._af321.tau=.1],['normal-exit',u=>u._af321.tau=.3,u=>u._af321.tau=null],['special-next',u=>{u._af285S=1;u._af285A=.001;},u=>{u._af285S=2;u._af285A=.017;}],['special-restart-same-phase',u=>{u._af285S=1;u._af285A=.001;},u=>u._af285A=.017],['special-exit',u=>{u._af285S=3;u._af285A=.001;},u=>{u._af285S=0;u._af285A=0;}],['grip-exit',u=>u._af321.P.bulkGrip=[1],u=>u._af321.P.bulkGrip=null]]){
 const a=fixture(orig),b=fixture(candidate);for(const [f,code] of [[a,'old'],[b,'new']]){const u=f.actor();first(u);f.frame(0,[u]);f.draw(u,'first',0);second(u);f.frame(17,[u]);const out=f.draw(u,'second',17);assert.equal(out.paint,code==='old'?'first':'second');assert.equal(out.baked,code==='old'?0:1);}reproduced++;cases.push(name);
}
// Existing hit/scale/lane/age and walking invalidations must remain equivalent.
for(const [name,change,t,V] of [['hits',u=>u._afHits++,17],['lane',u=>u.lane=2,17],['facing',()=>{},17,[-1,0,0,1,0,0]],['age',()=>{},49],['walk',u=>u._af321.p=.2,33]]){
 const out=[];for(const code of [orig,candidate]){const f=fixture(code),u=f.actor();if(name==='walk')u._af321.wW=.8;f.frame(0,[u]);f.draw(u,'first',0);change(u);f.frame(t,[u]);out.push(f.draw(u,'second',t,V));}assert.deepEqual(out[0],out[1]);assert.equal(out[1].baked,1);cases.push(name+'-legacy');
}
// Existing four-bake limit and reserved next actor: do not force fallback or exceed budget.
for(const n of [10,20,30,50]){
 const f=fixture(candidate),units=Array.from({length:n},()=>f.actor());const target=units.at(-1);
 f.frame(0,[target]);f.draw(target,'base',0);target._af285S=1;target._af285A=.017;
 f.frame(17,units);for(let i=0;i<4;i++)f.draw(units[i],'crowd'+i,17);
 const blocked=f.draw(target,'edge',17);assert.deepEqual(blocked,{handled:true,paint:'base',baked:0});assert.equal(f.c.af318SkinMade,4);
 assert.equal(f.c.afSkinNext,target);f.frame(33,units);assert.equal(f.c.afSkinTurn,target);const next=f.draw(target,'edge',33);assert.equal(next.paint,'edge');assert.equal(next.baked,1);cases.push('budget-'+n);
}
// Failed bake preserves prior cached body, and does not mark transition as completed.
{const f=fixture(candidate),u=f.actor();f.frame(0,[u]);f.draw(u,'base',0);u._af285S=1;f.frame(17,[u]);f.fail();assert.deepEqual(f.draw(u,'edge',17),{handled:true,paint:'base',baked:1});assert.equal(f.c.af318SkinCache.get(u).specialPhase,0);assert.equal(f.c.af318SkinMade,0);cases.push('failed-bake');}
const output=s.replace(orig,()=>candidate);assert.equal(output.replace(candidate,()=>orig),s);
console.log(JSON.stringify({source:hash,oldFunction:sha(orig),newFunction:sha(candidate),candidate:sha(output),cases:cases.length,reproduced,checks:cases,scope:'exact extracted scheduler with mock bake and draw; no native FPS or raster acceptance'},null,2));
if(process.argv[3])fs.writeFileSync(process.argv[3],output,{flag:'wx'});
