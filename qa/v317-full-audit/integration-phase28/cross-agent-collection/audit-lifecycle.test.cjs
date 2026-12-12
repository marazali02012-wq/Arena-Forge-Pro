'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const src=fs.readFileSync(process.env.AFP_HTML,'utf8');
function extract(a,b){const i=src.indexOf(a),j=src.indexOf(b,i+a.length);assert.ok(i>=0&&j>i);return src.slice(i,j);}
const start=src.indexOf('const AFP296_AUDIT=');const audit=src.indexOf('function afp296Audit(){',start);const end=src.indexOf('\n}',audit)+2;
assert.ok(start>=0&&audit>start&&end>audit);
const code=src.slice(start,end)+'\n'+extract('function af330StartMatch(){','function af330Uid(')+'\n globalThis.state=AFP296_AUDIT;';
function fixture(){const ctx=vm.createContext({window:{},console:{warn(){}},playing:true,elapsed:0,units:[],gameMode:'arena',af330NewSeed:()=>42,af330SeedRng(){},af330Match:null,af264Hidden:()=>false,af264Buried:()=>false});vm.runInContext(code,ctx);return {ctx,unit:(uid,lane=1)=>({uid,lane,x:.5,hp:10,team:'ally',heroType:'test',_vis:{},speed:.01}),run(t,units){ctx.elapsed=t;ctx.units=units;ctx.afp296Audit();},start(){ctx.af330StartMatch();ctx.elapsed=0;},get logs(){return ctx.window.__AFP296Issues||[];}};}
test('second match audit starts immediately after long first match',()=>{const f=fixture();f.start();f.run(119,[f.unit(1,4)]);assert.equal(f.logs.length,1);f.start();f.run(0,[f.unit(2,4)]);assert.equal(f.logs.length,2);});
test('reused UID reports separately in subsequent matches',()=>{const f=fixture();f.start();f.run(0,[f.unit(1,4)]);f.start();f.run(1,[f.unit(1,4)]);assert.equal(f.logs.length,2);});
test('distinct objects without assigned UID do not suppress each other',()=>{const f=fixture();f.start();f.run(0,[f.unit(0,4),f.unit(0,4)]);assert.equal(f.logs.length,2);});
test('same unit/reason is deduplicated, different reason preserved',()=>{const f=fixture(),u=f.unit(1,4);f.start();f.run(0,[u]);f.run(1,[u]);assert.equal(f.logs.length,1);u.x=NaN;f.run(2,[u]);assert.equal(f.logs.length,2);});
test('log stays bounded at 200 under 10000 distinct issues; seen is weak-keyed',()=>{const f=fixture();f.start();for(let i=0;i<10000;i++)f.ctx.afp296Issue(f.unit(i+1),'stress');assert.equal(f.logs.length,200);assert.equal(f.logs[0].uid,9801);assert.equal(f.logs[199].uid,10000);assert.equal(Object.prototype.toString.call(f.ctx.state.seen),'[object WeakMap]');});
test('new match discards prior timing and stuck/death tracking maps',()=>{const f=fixture();f.start();const u=f.unit(1);f.run(20,[u]);const old=[f.ctx.state.seen,f.ctx.state.stuck,f.ctx.state.deadSince];f.start();assert.equal(f.ctx.state.next,0);assert.ok(old.every((x,i)=>x!==[f.ctx.state.seen,f.ctx.state.stuck,f.ctx.state.deadSince][i]));f.run(0,[u]);f.run(4.5,[u]);assert.equal(f.logs.length,1);});
test('paused/nonplaying audit does not record new issue',()=>{const f=fixture();f.start();f.ctx.playing=false;f.run(0,[f.unit(1,4)]);assert.equal(f.logs.length,0);f.ctx.playing=true;f.run(0,[f.unit(1,4)]);assert.equal(f.logs.length,1);});
