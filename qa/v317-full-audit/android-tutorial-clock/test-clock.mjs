import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const html=fs.readFileSync(process.argv[2],'utf8');
const start=html.indexOf('function tick(ts){\n  af316Raf=0;');
const stop=html.indexOf('afp177Step(dt);',start);
assert(start>0&&stop>start);
const tick=html.slice(start,stop)+'}finally{}}';
const scenarios=[
  ['first tutorial awaiting card',true,true,0,0],
  ['first tutorial after real card',true,true,1,.1],
  ['normal duel',false,false,0,.1],
  ['other training',true,false,0,.1],
  ['stale marker outside training',false,true,0,.1]
];
for(const [name,af35Training,marker,deployed,expected] of scenarios){
  const s={af316Raf:0,playing:true,elapsed:0,last:0,lastPresentedFrame:0,battlePaused:false,LOW_POWER_DEVICE:false,af222W:{cap:false},performance,AFPReplay:{tickDt:n=>n},gameSpeed:1,af35Training,window:{__afpFtueBattle:marker?{}:null},matchStats:{deployed},draw:()=>{},af222Meas:false,af222T0:0}; 
  vm.runInNewContext(tick+';tick(1000);',s);
  assert.equal(s.elapsed,expected,name);
  assert.equal(s.last,1000,name+' no accumulated wait');
  console.log('PASS',name);
}
