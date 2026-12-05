'use strict';
const assert=require('assert/strict'),read=p=>JSON.parse(require('fs').readFileSync(p));
const [old,next]=process.argv.slice(2).map(read);
const sim=r=>({label:r.label,init:r.init,errors:r.errors,trace:r.trace.map(({depth,paint,rx,...game})=>game)});
assert.equal(old.length,14);assert.equal(next.length,14);
assert.deepEqual(old.map(sim),next.map(sim));
const data=next.map(c=>{
 const hit=c.trace.find(r=>r.hits.length),visual=c.trace.findIndex(r=>r.phase===3);
 return {label:c.label,buriedTicks:c.trace.filter(r=>r.buried).length,damageEvents:hit?.hits??[],
  reactions:hit?.rx.map(x=>x&&{name:x.name,direction:x.direction})??[],emergenceFrame:visual,
  hp:c.trace.at(-1).hp,depth:visual>=0?c.trace[visual].depth:0};
});
for(const c of data.filter(x=>x.label.endsWith('-split')))assert.equal(c.reactions[0].direction,-c.reactions[1].direction);
console.log(JSON.stringify({pairs:14,parity:true,ticksPerSide:next.reduce((n,c)=>n+c.trace.length,0),data},null,2));
