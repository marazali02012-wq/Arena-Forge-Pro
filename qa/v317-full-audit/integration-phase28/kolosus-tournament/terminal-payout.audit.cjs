'use strict';
// Run against the pinned private relay with no network or production data.
const assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const {readFileSync}=require('node:fs');
const {test}=require('node:test');
const {wire}=require('./wire-server.cjs');

const path=process.argv[2];
assert.equal(execFileSync('git',['hash-object',path],{encoding:'utf8'}).trim(),'324d891a17a559e8013bcda0c88279010cd46fa1');
const baseline=readFileSync(path,'utf8');
function load(source){
 const start=source.indexOf('function rewardDecision(');
 const end=source.indexOf('// Server-owned trophy changes.',start);
 assert(start>=0&&end>start);
 const flags={pruneLogs:()=>{},MIN_REWARD_SECONDS:0,isFlagged:()=>false,pairCount:()=>0,PAIR_REWARD_LIMIT:3,dailyCount:()=>0,DAILY_REWARD_LIMIT:10};
 return new Function(...Object.keys(flags),source.slice(start,end)+'\nreturn rewardDecision;')(...Object.values(flags));
}
const before=load(baseline),after=load(wire(baseline).source);
const cases=[
 ['portal',{}, {},true],
 ['timeout draw',{}, {reason:'timeout',winnerSeat:0},true],
 ['flag', {modeId:'flag'}, {reason:'flags'},true],
 ['concession', {concedeFrom:2}, {reason:'opponent-concede'},true],
 ['missing terminal', {finalSnapshotSeq:0,lastStateMsg:null}, {},false],
 ['different match', {lastStateMsg:{state:{final:{matchId:'elsewhere',resultId:'r1:room',winnerSeat:1}}}}, {},false],
 ['different winner', {}, {winnerSeat:2},false],
 ['invalid mode reason', {modeId:'flag'}, {},false],
 ['unrecognized terminal reason', {}, {reason:'end'},false],
 ['different result reference', {invalidReportId:true}, {},false],
];
for(const [name,fields,change,allowed] of cases)test(name,()=>{
 const outcome={kind:'consensus',winnerSeat:1,reason:'portal',...change};
 const resultId='r1:room';
 const room={id:'room',modeId:'arena',recordId:'record',startAtMs:1,seats:{1:'a',2:'b'},finalSnapshotSeq:1,
  lastStateMsg:{state:{final:{matchId:'room',resultId,winnerSeat:change.reason==='timeout'?0:1}}},...fields};
 room.results=new Map([['a',{resultId,reason:outcome.reason}],['b',{resultId:fields.invalidReportId?'different':resultId,reason:fields.concedeFrom?'concede':outcome.reason}]]);
 assert.equal(before(room,outcome)[1],true);
 const decision=after(room,outcome);
 assert.deepEqual(decision,{1:allowed,2:allowed,block:allowed?null:'terminal_unconfirmed'});
});
