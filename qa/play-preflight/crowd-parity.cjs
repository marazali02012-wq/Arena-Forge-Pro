const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const [before,after]=process.argv.slice(2).map(f=>fs.readFileSync(f,'utf8'));
function engine(s){
 const i=s.indexOf('function moveUnitWithSpacing(u, delta){');assert(i>=0);
 const z=s.indexOf('\nlet af316Raf',i);assert(z>i);
 const body=s.slice(i,z);
 const sandbox={gameMode:'arena',units:[],gapCalls:0,af264Rooted:()=>false,af264Buried:u=>u.buried,af264Hidden:u=>u.hidden,af290Unit:()=>null,af310MeleeClearance:()=>0,af34055CanCrowdPortal:()=>false};
 sandbox.requiredUnitGap=(a,b)=>{sandbox.gapCalls++;return b.gap};
 vm.createContext(sandbox);vm.runInContext(body,sandbox);
 return sandbox;
}
const a=engine(before),b=engine(after);
let seed=84439207;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
function scenario(index){
 const unit={team:index%2?'ally':'enemy',hp:80,x:.45,lane:index%3,phase:rand(),_afCrowdWait:[0,.1,.24,.42,.6][index%5],_afCrowdPassActive:index%7===0?1:0,_afCrowdPassSide:index%9===0?2:-1};
 const units=[unit];
 for(let j=0;j<48;j++)units.push({team:rand()<.7?unit.team:unit.team==='ally'?'enemy':'ally',lane:rand()<.65?unit.lane:0,x:Math.round((.38+rand()*.14)*1000)/1000,hp:rand()<.1?0:30,isBarrier:rand()<.08,hidden:rand()<.08,buried:rand()<.08,gap:.008+rand()*.06,_afCrowdPassSide:-1,_afCrowdPassActive:rand()<.2?1:0});
 if(index%11===0){unit._afMeleeSlotActive=1;unit._afMeleeFlankSide=1;unit._afMeleeFlankTarget=unit._afTgt=units[1];}
 return units;
}
function run(e,units,d){e.units=structuredClone(units);e.moveUnitWithSpacing(e.units[0],d);return e.units[0];}
const cases=4096;
for(let k=0;k<cases;k++){
 const units=scenario(k), d=rand()*.018*(k%4<2?1:-1);
 assert.deepEqual(run(a,units,d),run(b,units,d),'case '+k);
}
assert(b.gapCalls<a.gapCalls);
console.log(JSON.stringify({cases,originalGapCalls:a.gapCalls,candidateGapCalls:b.gapCalls}));
