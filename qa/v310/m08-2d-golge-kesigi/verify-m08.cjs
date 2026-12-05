'use strict';
const assert=require('assert/strict'),fs=require('node:fs');
const [old,next]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p)));
const sim=r=>({label:r.label,init:r.init,errors:r.errors,trace:r.trace.map(({squash,paint,rx,...x})=>x)});
assert.equal(old.length,16);assert.equal(next.length,16);
assert.deepEqual(old.map(sim),next.map(sim));
const records=next.map((r,j)=>{
 const hit=r.trace.find(x=>x.hits.length),tx=r.trace.at(-1),pre=x=>x.trace.filter(y=>y.phase===1||y.phase===2).reduce((a,y)=>a+y.paint.filter(f=>f.state==='attack'&&f.tile>=2).length,0);
 return {scenario:r.label,ticks:r.trace.length,hiddenTicks:r.trace.filter(x=>x.hidden).length,hits:tx.hits,hitReactions:hit?.rx.map(x=>x?.name||null)??[],hp:tx.hp,earlySlashDraws:{before:pre(old[j]),after:pre(r)}};
});
assert.ok(records.filter(r=>r.scenario.endsWith('-normal')).every(x=>x.earlySlashDraws.before>0&&x.earlySlashDraws.after===0));
console.log(JSON.stringify({pairs:16,parity:true,ticksPerSide:records.reduce((n,r)=>n+r.ticks,0),records},null,2));
