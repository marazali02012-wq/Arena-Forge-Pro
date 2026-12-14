'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto'),vm=require('node:vm');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const raw=fs.readFileSync(process.argv[2]);
a.equal(sha(raw),'8176b0fe1e75eec8d8d0630005fc11544c9cacbfccc43d28dc343c69f54b0bd6','legacy QA fixture pin');
const probe=fs.readFileSync(process.argv[3],'utf8').replace('observerAvailable,taskTraceTruncated,hitchCount,hitches:', 'observerAvailable,taskTraceTruncated,hitchCount,taskDurations:[...tasks.values()].map(([a,b])=>b-a),hitches:');
a(probe.includes('taskDurations:'));
let fixture=raw.toString();
const edits=[
 ["  const frame=[],draws=[],long=[],heap=[]","  const frame=[],draws=[],heap=[]"],
 ["  const obs=new PerformanceObserver(list=>{for(const x of list.getEntries())long.push(x.duration);});\n  try{obs.observe({type:'longtask'});}catch(_){}","  const probe=__v328MakeHitchProbe();let hitchResult=null,probeClosed=false;\n  const finishProbe=()=>{probeClosed=true;return probe.finish();};"],
 ["try{const a=performance.now();draw(1/60);draws.push([t-first,performance.now()-a]);}","try{const a=performance.now();draw(1/60);const b=performance.now();draws.push([t-first,b-a]);probe.frame(t,a,b);}"],
 ["   return {count,seconds,frame,draws,long,heap","   hitchResult=finishProbe();\n   return {count,seconds,frame,draws,long:hitchResult.taskDurations,hitch:hitchResult,heap"],
 ["if(next)cancelAnimationFrame(next);obs.disconnect();units=original;window.__v328SectionTotals=null;","if(next)cancelAnimationFrame(next);try{if(!probeClosed)finishProbe();}finally{units=original;window.__v328SectionTotals=null;}"]
];
for(const [old,n] of edits){a.equal(fixture.split(old).length,2,'unique fixture anchor');fixture=fixture.replace(old,n);}
const out='const __v328MakeHitchProbe=(()=>{\n'+probe.replace(/if\(typeof module[^\n]*\n/,'')+'\nreturn createProbe;\n})();\n'+fixture;
new vm.Script(out);
process.stdout.write(out);
