const fs=require('node:fs'), A=require('node:assert/strict'), vm=require('node:vm'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]);const sha=crypto.createHash('sha256').update(raw).digest('hex');A.equal(sha,'d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b');
const s=raw.toString('utf8');
function take(start,end){const i=s.lastIndexOf(start),j=s.indexOf(end,i+1);A.ok(i>=0&&j>i);return s.slice(i,j);}
const fns=take('function af328Week(d){','\n/* Savaş sonu kaydı:')+take('var AF328_WEEKLY=','\nfunction af328AchVal(')+take('function af328Claim(kind,id){','\n/* ---------------- gelen kutusu');
let t;
class Calendar extends Date {
 constructor(...args){super(...(args.length ? args : [t]));}
 static now(){return t}
}
const cases=[];
function scenario(label,before,same,after,expectedPrevious,expectedNext){
 t=Date.parse(before);
 const p={credits:450,trophies:25,af328:{id:'AFP-ABCDEFGH',name:'QA',avatar:'archer',created:t-86400000,history:[{id:'old-battle'}],
     ach:{claimed:['win1']},weekly:{week:expectedPrevious,progress:{battles:15,wins:2,abilities:3,portals:4},claimed:['w_b']}}};
 let saves=0;
 const c={Date:Calendar,profile:p,HERO_INFO:{archer:{}},saveProfile:()=>{saves++;return true;},AF328_ACH:[]};vm.createContext(c);vm.runInContext(fns,c);
 function get(){return JSON.parse(JSON.stringify(c.af328P()))}
 let a=get();A.equal(a.weekly.week,expectedPrevious);A.deepEqual(a.weekly.claimed,['w_b']);A.equal(a.weekly.progress.battles,15);
 t=Date.parse(same);A.equal(get().weekly.week,expectedPrevious);A.deepEqual(get().weekly.claimed,['w_b']);A.ok(c.af328Claim('week','w_b'));A.equal(saves,0);
 t=Date.parse(after);a=get();A.equal(a.weekly.week,expectedNext);
 A.deepEqual(a.weekly.progress,{battles:0,wins:0,abilities:0,portals:0});A.deepEqual(a.weekly.claimed,[]);
 A.equal(p.credits,450);A.equal(p.trophies,25);A.deepEqual(a.ach.claimed,['win1']);A.deepEqual(a.history,[{id:'old-battle'}]);
 A.ok(c.af328Claim('week','w_b'));A.equal(saves,0);A.equal(p.credits,450);
 get();get();A.equal(saves,0);A.equal(p.credits,450);
 cases.push({label,previous:expectedPrevious,next:expectedNext,oldRewardKept:true,oldProgressNotCarried:true,noNewReceiptOrDeposit:true});
}
scenario('ISO local week boundary','2026-12-10T09:00:00+03:00','2026-12-13T23:59:59+03:00','2026-12-14T00:00:00+03:00','2026-H50','2026-H51');
scenario('ISO year crossing unlike calendar year','2026-12-31T23:59:59+03:00','2027-01-03T23:59:59+03:00','2027-01-04T00:00:00+03:00','2026-H53','2027-H01');
console.log(JSON.stringify({sha,timezone:Intl.DateTimeFormat().resolvedOptions().timeZone,cases,scope:'game source on an isolated simulated clock, no browser or account'}));
