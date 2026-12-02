'use strict';
// Isolated execution of the actual movement function, not a full match.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function run(path){
 const s=fs.readFileSync(path,'utf8');
 const body=s.slice(s.indexOf('function moveUnitWithSpacing(u, delta){'),s.indexOf('let af316Raf=0;'));
 assert.ok(body.startsWith('function moveUnitWithSpacing')&&body.endsWith('\n'));
 const card='af37_kilicli_asker';
 const m=(team,x,extra={})=>({team,x,lane:1,hp:106,heroType:card,...extra});
 // Sword card range .066; swarm radius .012+.012+.005=.029 from original data.
 const c=vm.createContext({gameMode:'arena',units:[],af264Rooted:u=>!!u.rooted,af264Buried:u=>!!u.buried,af264Hidden:u=>!!u.hidden,afp179IsBuried:u=>!!u.buried,af290Unit:u=>!u.isBarrier&&u.heroType===card?{}:undefined,unitAttackRange:()=>.066,requiredUnitGap:()=>.029,af34055CanCrowdPortal:()=>false});
 vm.runInContext(body,c);
 const move=(a,b,delta)=>{c.units=[a,b];c.moveUnitWithSpacing(a,delta);return a.x;};
 const cases={ally:move(m('ally',.47),m('enemy',.49),.04),enemy:move(m('enemy',.53),m('ally',.51),-.04),approach:move(m('ally',.40),m('enemy',.49),.08),away:move(m('ally',.47),m('enemy',.49),-.02),otherLane:move(m('ally',.47),m('enemy',.49,{lane:2}),.04),hidden:move(m('ally',.47),m('enemy',.49,{hidden:true}),.04),locked:move(m('ally',.47,{_afPortalLock:1}),m('enemy',.49),.04),otherRole:move(m('ally',.47),m('enemy',.49,{heroType:'mage'}),.04),friendly:move(m('ally',.40),m('ally',.49),.08),barrier:move(m('ally',.40),m('enemy',.49,{isBarrier:true}),.08)};
 return cases;
}
const [base,candidate]=process.argv.slice(2).map(run);
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-9,`${a} != ${b}`);
assert.ok(base.ally>.49&&base.enemy<.51,'original crossing not reproduced');
near(candidate.ally,.47);near(candidate.enemy,.53);near(candidate.approach,.461);
for(const k of ['away','otherLane','hidden','locked','otherRole','friendly','barrier'])near(candidate[k],base[k]);
console.log(JSON.stringify({base,candidate,checks:11,scope:'isolated movement function with stubbed dependencies; not actual tick or visual test'},null,2));
