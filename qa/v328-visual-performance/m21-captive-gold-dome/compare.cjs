const a=require('assert/strict'),R=require('./red.json'),G=require('./green.json');
a.equal(R.source,G.source);a.equal(R.asset,G.asset);a.equal(R.tests,60);a.equal(G.tests,60);
let fixes=0,controls=0;
const scrub=x=>{const {green,hidden,...z}=x;return z;};
for(let i=0;i<R.rows.length;i++){
 const r=scrub(R.rows[i]),g=scrub(G.rows[i]);
 if(['absorbed','depleted'].includes(r.mode)){
  a(R.rows[i].hidden===false&&G.rows[i].hidden===true);
  a.equal(r.held.draws.length,2);a.equal(g.held.draws.length,1);
  a.notEqual(r.held.hash,g.held.hash);a.equal(g.held.hash,g.isolatedOther.hash);a(r.otherPenalty>.16);
  for(const k of Object.keys(r))if(k!=='held'&&k!=='otherPenalty')a.deepEqual(r[k],g[k],k);
  fixes++;
 }else{a.deepEqual(r,g);controls++;}
}
a.equal(fixes,24);a.equal(controls,36);
console.log(JSON.stringify({base:R.source,fixes,controls,changesOnlyHeldCommittedDomeRaster:true},null,2));
