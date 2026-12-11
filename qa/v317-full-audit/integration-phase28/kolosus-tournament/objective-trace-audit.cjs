'use strict';
// Actual objective engine function bodies, synthetic unit trajectories, no card combat or renderer.
const fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto'),a=require('node:assert/strict');
const {observe,terminal}=require('./objective-check.cjs');
const raw=fs.readFileSync(process.argv[2]);
a.equal(crypto.createHash('sha256').update(raw).digest('hex'),'cd0c78f716bce1cf908cd699902934510c62941e8e346d642af6e9320f5ba537');
const s=raw.toString('utf8');
function cut(start,end){const i=s.indexOf(start),j=s.indexOf(end,i+start.length);a.ok(i>=0&&j>i,start);return s.slice(i,j);}
const init=cut('function newColossusState(){',' function initColossusContext(');
const step=cut('function colossusStep(){',' const tickWithColossus=tick;');
const snapshot=cut('const oldCreate=api.createOnlineSnapshot;','  const oldApply=api.applyOnlineSnapshot;');
const apply=cut('const oldApply=api.applyOnlineSnapshot;','\n }\n function colossusStep(){');
const timeout=cut('const timeoutWithColossus=resolveMatchTimeout;',' const endWithColossus=endGame;');
const helpers=cut('const clamp=(n,a,b)=>Math.max(a,Math.min(b,Number(n)||0));\n const guildCtx=', ' const baseRaidState=afpBossRaidState;');
function make(){
 const state={window:{__AFPOnlineContext:{active:true,modeId:'colossus',authority:true}},playing:true,gameMode:'duel',elapsed:0,units:[],ended:null,baseTimeoutCalled:false,resolveMatchTimeout:()=>{state.baseTimeoutCalled=true;},af327TimeUp:()=>false,showBattleEvent:()=>{},af327DealDamage:()=>{},endGame:(win,text,options)=>{state.ended={winner:win===null?0:win?1:2,text,options};state.playing=false;},api:{createOnlineSnapshot:()=>({elapsed:state.elapsed,units:[],allyPortalHp:[39819,39819,39819],enemyPortalHp:[39819,39819,39819]}),applyOnlineSnapshot:()=>true}};
 vm.runInNewContext(helpers+'\n'+init+'\n'+step+'\n'+snapshot+'\n'+apply+'\n'+timeout+'\nwindow.__AFPColossusState=newColossusState();\nthis.step=colossusStep;',state);
 return state;
}
const group=(team,count,mass=2,x=.5)=>Array.from({length:count},(_,i)=>({team,hp:1000,mass,x,lane:i%3}));
const mirror=(o)=>({hp:o.hp,maxHp:o.maxHp,control:-o.control,owner:o.owner==='ally'?'enemy':o.owner==='enemy'?'ally':null,x:1-o.x,score:{ally:o.score.enemy,enemy:o.score.ally},pulse:o.pulse,phase:o.phase});
let total=0, traces=[];
for(const reverse of [false,true])for(const scenario of ['empty','balanced','unilateral','dense','alternating','late','excluded','slow-frames'])for(const gap of [1,9,60]){
 const f=make(),follower=make();follower.window.__AFPOnlineContext.authority=false;
 const ally=reverse?'enemy':'ally',enemy=reverse?'ally':'enemy';let steps=0,samples=0;const room={};
 for(let i=1;f.playing&&f.elapsed<180;i++){
  const dt=scenario==='slow-frames'?.16:1/60;f.elapsed=Math.min(180,i*dt);
  switch(scenario){case 'empty':f.units=[];break;case 'balanced':f.units=[...group(ally,3),...group(enemy,3)];break;case 'unilateral':f.units=group(ally,3);break;case 'dense':f.units=group(ally,12,4);break;case 'alternating':f.units=group(Math.floor(f.elapsed/23)%2?enemy:ally,3);break;case 'late':f.units=f.elapsed>173?group(ally,4):[];break;case 'excluded':f.units=[...group(ally,3,2,.1),...group(ally,3).map(u=>({...u,isCommander:true})),...group(enemy,3).map(u=>({...u,isBarrier:true}))];break;case 'slow-frames':f.units=group(ally,2);break;}
  if(f.elapsed>=180){a.equal(f.af327TimeUp(),true);f.resolveMatchTimeout();}else f.step();
  steps++;if(i%gap===0||f.ended){const st=f.api.createOnlineSnapshot();a.equal(observe(room,st),null,JSON.stringify({scenario,reverse,gap,elapsed:f.elapsed,st:st.colossus}));follower.elapsed=f.elapsed;a.equal(follower.api.applyOnlineSnapshot(st,++samples),true);const got=follower.window.__AFPColossusState,want=mirror(st.colossus);for(const k of ['hp','maxHp','control','owner','x','pulse','phase'])a.ok(typeof want[k]==='number'?Math.abs(got[k]-want[k])<1e-9:got[k]===want[k],k);a.equal(got.score.ally,want.score.ally);a.equal(got.score.enemy,want.score.enemy);}
 }
 a.ok(f.ended);a.equal(f.baseTimeoutCalled,false);a.equal(f.ended.options.suppressRewards,true);room.finalSnapshotSeq=samples;a.equal(terminal(room,f.ended.winner,'objective'),null);for(const w of [0,1,2].filter(x=>x!==f.ended.winner))a.ok(terminal(room,w,'objective'));
 total+=samples;traces.push({scenario,reverse,gap,steps,samples,winner:f.ended.winner,elapsed:f.elapsed,score:f.window.__AFPColossusState.score});
}
console.log(JSON.stringify({scope:'extracted actual objective step, snapshot creation/application and timeout functions; synthetic units and damage stub',traces:traces.length,snapshots:total,passed:traces.length,results:traces},null,2));
