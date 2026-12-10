// Exact Phase 28 movement-source probe; not a full match or the original 88/89 repro.
const fs=require('node:fs'), crypto=require('node:crypto'), vm=require('node:vm'), assert=require('node:assert/strict');
const raw=fs.readFileSync(process.argv[2]);
assert.equal(crypto.createHash('sha256').update(raw).digest('hex'),'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c');
const src=raw.toString('utf8');
const start=src.indexOf('function moveUnitWithSpacing(u, delta){');
const end=src.indexOf('\nlet af316Raf=',start); assert(start>=0&&end>start);
const code=src.slice(start,end);
assert(src.includes('phase:Math.random()*7'));
assert(code.includes('Math.floor(Math.abs(u.phase||0)*10)%2'));
function trace(lane,team,phase){
  const dir=team==='ally'?1:-1;
  const u={lane,team,phase,x:.4,hp:100,_afCrowdWait:.24};
  const front={lane,team,x:.4+dir*.04,hp:100};
  const sandbox={units:[u,front],gameMode:'arena',window:{},af264Rooted:()=>false,af264Buried:()=>false,af290Unit:()=>null,af34055CanCrowdPortal:()=>false,requiredUnitGap:()=>.04};
  vm.createContext(sandbox);vm.runInContext(code,sandbox);
  const result=[];
  sandbox.moveUnitWithSpacing(u,dir*.01);
  result.push({tick:1,x:u.x,side:u._afCrowdPassSide,hp:u.hp});
  // Prescribed equal blocker-side state for both runs: controlled fixture, not natural simulation.
  front._afCrowdPassActive=1;front._afCrowdPassSide=1;
  sandbox.moveUnitWithSpacing(u,dir*.01);
  result.push({tick:2,x:u.x,side:u._afCrowdPassSide,hp:u.hp});
  return result;
}
let same=0,diverged=0;
for(const team of ['ally','enemy']) for(const lane of [0,1,2]){
 const a=trace(lane,team,.05),b=trace(lane,team,.15);
 assert.deepEqual(a,trace(lane,team,.05));
 if(lane===1){assert.notEqual(a[0].side,b[0].side);assert.notEqual(a[1].x,b[1].x);diverged++;}
 else {assert.deepEqual(a,b);same++;}
 console.log(JSON.stringify({team,lane,a,b}));
}
console.log(JSON.stringify({outerLaneEqual:same,centerLaneDivergence:diverged,scope:'isolated real moveUnitWithSpacing, stubbed geometry, prescribed blocker side; no HP divergence/full match claim'}));
