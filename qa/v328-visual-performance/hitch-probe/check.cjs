'use strict';
const a=require('node:assert/strict');
const {createProbe}=require('./probe.cjs');
let pending=[];let off=false;let installed=false;
class Observer {
 constructor(cb){this.cb=cb}
 observe(opt){a.deepEqual(opt,{type:'longtask'});installed=true}
 takeRecords(){const p=pending;pending=[];return p}
 disconnect(){a.equal(pending.length,0);off=true}
}
const p=createProbe({Observer,threshold:40,hitchCap:4});
p.frame(100,102,108);p.frame(116,117,126);p.frame(349,351,354);
pending=[{startTime:95,duration:20},{startTime:150,duration:52},{startTime:337,duration:30},{startTime:350,duration:100}];
const out=p.finish();
a(installed&&off);
a.equal(out.observerAvailable,true);
a.equal(out.hitchCount,1);
a.deepEqual(out.hitches[0],{from:116,to:349,gap:233,previousDraw:9,currentDraw:3,mainThreadTaskOverlap:64,taskCount:2});
a.throws(()=>p.frame(365,366,367),/finished/);
const absent=createProbe({Observer:null,threshold:40});
absent.frame(1,2,5);absent.frame(101,102,110);const no=absent.finish();
a.equal(no.observerAvailable,false);a.equal(no.hitches[0].mainThreadTaskOverlap,null);a.equal(no.hitches[0].taskCount,null);
class Mixed extends Observer{
 observe(){this.cb({getEntries:()=>[{startTime:1,duration:60},{startTime:1,duration:60},{startTime:50,duration:30}]});}
 disconnect(){}
}
const mixed=createProbe({Observer:Mixed,threshold:40,hitchCap:1});
mixed.frame(0,0,3);mixed.frame(60,60,61);mixed.frame(180,180,181);
const x=mixed.finish();a.equal(x.hitchCount,2);a.equal(x.hitches[0].mainThreadTaskOverlap,20);a.equal(x.hitches[0].taskCount,2);
class Overflow extends Observer{
 observe(){this.cb({getEntries:()=>[{startTime:0,duration:55},{startTime:55,duration:55}]});}
 disconnect(){}
}
const overflow=createProbe({Observer:Overflow,threshold:25,taskCap:1});
overflow.frame(0,0,4);overflow.frame(60,60,65);const y=overflow.finish();
a.equal(y.taskTraceTruncated,true);a.equal(y.hitches[0].mainThreadTaskOverlap,null);
console.log('4 fixture cases PASS: final buffered records, unavailable observer, interval cap/dedupe, trace overflow');
