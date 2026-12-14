'use strict';
const vm=require('node:vm'),fs=require('node:fs'),a=require('node:assert/strict');
const code=fs.readFileSync(process.argv[2],'utf8');
function fixture({throwDraw=false,noObserver=false}={}){
 let now=100,pending=[{startTime:140,duration:60}],disconnected=0,scheduled=0;
 class Perf{
  observe(o){a.equal(o.type,'longtask');}
  takeRecords(){const q=pending;pending=[];return q;}
  disconnect(){disconnected++;}
 }
 const frames=[100,116,349], units=[0,1,2,3].map(i=>({i,team:i<2?'ally':'enemy',hp:100}));
 const scope={window:{},playing:true,units,PerformanceObserver:noObserver?undefined:Perf,performance:{now:()=>now},document:{querySelector:()=>({width:800})},requestAnimationFrame(fn){const t=frames[scheduled++];a.notEqual(t,undefined);queueMicrotask(()=>{now=t+1;fn(t)});return scheduled;},cancelAnimationFrame(){},draw(){if(throwDraw)throw Error('fixture draw failed');now+=3;}};
 vm.runInNewContext(code,scope);
 return {run:()=>scope.window.__v328RenderFixture(50,.2),restored:()=>scope.units===units,counts:()=>[disconnected,pending.length]};
}
(async()=>{
 const a1=fixture(),x=await a1.run();a(a1.restored());a.deepEqual(a1.counts(),[1,0]);a.equal(x.draws.length,3);a.equal(x.long[0],60);a.equal(x.hitch.hitches[0].gap,233);a.equal(x.hitch.hitches[0].mainThreadTaskOverlap,60);
 const a2=fixture({throwDraw:true});await a.rejects(a2.run(),/fixture draw failed/);a(a2.restored());a.deepEqual(a2.counts(),[1,0]);
 const a3=fixture({noObserver:true});const z=await a3.run();a(a3.restored());a.equal(z.hitch.observerAvailable,false);a.equal(z.hitch.hitches[0].mainThreadTaskOverlap,null);a.equal(z.long.length,0);
 console.log('3 QA wiring tests PASS: buffered 233/60 ms evidence, draw throw cleanup, unsupported observer');
})().catch(e=>{console.error(e);process.exitCode=1});
