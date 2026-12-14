'use strict';
// Source-only diagnostic. Reads EXACT V328 64fbc0db HTML. Never writes a game file.
// Exit 0 means we reproduced the two blockers, NOT that a cap passed.
const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
if(process.argv.length!==3){console.error('Usage: node fps-render-gates.cjs EXACT_V328_HTML');process.exit(2);}
const raw=fs.readFileSync(process.argv[2]);
const sha=crypto.createHash('sha256').update(raw).digest('hex');
a.equal(sha,'64fbc0db644eefba2d8f538859310cb736f4418ae49be5058a89a80f9726e59d');
a.equal(raw.length,121637962);
function read(s,e){
 const p=raw.indexOf(s),q=raw.indexOf(e,p+Buffer.byteLength(s));
 a(p>=0&&q>p,'missing exact source boundaries');
 a.equal(raw.lastIndexOf(s),p,'ambiguous source boundary');
 return raw.subarray(p,q).toString();
}
const graveDraw=read('function drawFallenUnits(', '\n}')+'\n}';
const wire=read('graves:fallenUnits.filter(', ',...(flags?').slice(7);
const graveFixture=new Function('life',`
 let fallenUnits=[{grave:true,af310DeathId:7,life,max:1,heroType:'M',team:'ally',lane:1,x:.5}],LOW_POWER_DEVICE=false,playing=true,window={},units=[],HERO_INFO={M:{}};
 const laneX=x=>x*740,laneY=()=>150;
`+graveDraw+`;return {paint:drawFallenUnits,read:()=>`+wire+`};`);
const stock=graveFixture(.025),naive=graveFixture(.025),dt=1/60;
stock.paint(dt);
const normal=stock.read()[0].life,skipped=naive.read()[0].life;
a(Math.abs(normal-(.025-dt))<1e-12);a.equal(skipped,.025);
a.notEqual(normal,skipped,'an interim host receipt differs even if catch-up eventually matches');
stock.paint(dt);naive.paint(dt*2);
a.deepEqual(naive.read(),stock.read(),'positive control: both expire after next paint');

const sampler=read('function af321PerfSample(', '\n}')+'\n}';
const sampleFixture=new Function(`
 let now=0,drop=0,LOW_POWER_DEVICE=false,DPR=2,af321LastDraw=0,af321IvEma=0,
 af321PerfEma=0,af321PerfSlow=0,af3711ResizePending=false,window={},console={info(){}},
 AF321={degradeDPR(){drop++;return true;},preferredDPR(){return 1.5;}},
 performance={now:()=>now};
`+sampler+`;return {paint:t=>{now=t;af321PerfSample(2);},read:()=>({drops:drop,interval:af321IvEma})};`);
const s60=sampleFixture(),s30=sampleFixture();
for(let i=1;i<=180;i++){s60.paint(i*1000/60);s30.paint(i*1000/30);}
a.equal(s60.read().drops,0);
a.equal(s30.read().drops,1,'intentional 30 FPS alone currently triggers a needless DPR step');

const tick=read('function tick(ts){','\n}');
const poll=tick.indexOf('af276PollGamepad(ts)'),replay=tick.indexOf('AFPReplay.tickDt('),sim=tick.indexOf('elapsed+=dt');
const gate=tick.split('\n').find(s=>s.includes('if((LOW_POWER_DEVICE||af222W.cap)&&'));
a(gate&&poll>=0&&poll<tick.indexOf(gate)&&tick.indexOf(gate)<replay&&replay<sim);
const admitted=new Function('LOW_POWER_DEVICE','af222W','ts','lastPresentedFrame','RENDER_FRAME_MS',gate+'\nreturn true;');
a.equal(admitted(false,{cap:false},1000/60,0,1000/30),true);
a.equal(admitted(false,{cap:true},1000/60,0,1000/30),undefined);
a.equal(admitted(true,{cap:false},1000/60,0,1000/30),undefined);
a.equal(admitted(false,{cap:true},1000/30,0,1000/30),true);
console.log(JSON.stringify({
 sha,scope:'exact-source controlled fixtures; no browser, match, Android or feature acceptance',
 earlyCap:'stock gate rejects the 60 Hz tick before replay dt and elapsed',
 interimGrave:{normal,skipped,catchupExpired:stock.read().length===0},
 forced30Dpr:{control60:s60.read(),intentional30:s30.read()},feature:'HOLD'
},null,2));
