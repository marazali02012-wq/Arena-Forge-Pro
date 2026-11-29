'use strict';
// Isolated check of the actual production movement function; game dependencies are controlled.
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const html=fs.readFileSync(process.env.AFP_HTML||path.join(__dirname,'../app/src/main/assets/www/index.html'),'utf8');
const marker='function moveUnitWithSpacing(u, delta){';
assert.equal(html.split(marker).length,2,'unique movement function');
const start=html.indexOf(marker),end=html.indexOf('let af316Raf=',start);
assert.ok(end>start,'movement function boundary');
const c=vm.createContext({gameMode:'arena',units:[],af264Rooted:u=>!!u.rooted,af264Buried:u=>!!u.buried,afp179IsBuried:u=>!!u.oldBuried,af264Hidden:u=>!!u.hidden,af34055CanCrowdPortal:()=>false,requiredUnitGap:()=>.07,unitAttackRange:u=>u.range??.055});
vm.runInContext(html.slice(start,end),c);
function run(team,lane,dx,startX,targetX,overrides={},targetOverrides={}){
  const u={team,lane,x:startX,hp:100,...overrides};
  const e={team:team==='ally'?'enemy':'ally',lane,x:targetX,hp:100,...targetOverrides};
  c.units=[u,e];c.moveUnitWithSpacing(u,dx);return {u,e};
}
for(let lane=0;lane<3;lane++)for(const team of ['ally','enemy']){
 const sign=team==='ally'?1:-1;
 test(`ordinary hostile crossing ${team} lane ${lane}`,()=>{
   const {u,e}=run(team,lane,sign*.02,.5-sign*.01,.5);
   assert.ok(sign*(u.x-e.x)<0,'crossed to '+u.x);
 });
 test(`approach stays within short attack reach ${team} lane ${lane}`,()=>{
   const {u,e}=run(team,lane,sign*.10,.5-sign*.10,.5,{range:.05},{range:.07});
   assert.ok(sign*(u.x-e.x)<0);assert.ok(Math.abs(u.x-e.x)<=.05+1e-9);assert.ok(Math.abs(u.x-e.x)>.001);
 });
}
for(const [name,own,other] of [['hidden mover',{hidden:true},{}],['hidden foe',{},{hidden:true}],['buried foe',{},{buried:true}],['legacy buried foe',{},{oldBuried:true}],['captured foe',{},{_afp177CaptiveBy:{}}],['dead foe',{},{hp:0}],['other lane',{},{lane:2}]])test(name+' does not create a new blocker',()=>{
 const {u}=run('ally',1,.02,.49,.5,own,other);assert.ok(u.x>.5);
});
test('moving away remains possible',()=>{const {u}=run('ally',1,-.02,.49,.5);assert.ok(u.x<.49);});
test('friendly normal spacing retained',()=>{const {u}=run('ally',1,.02,.49,.5,{}, {team:'ally'});assert.equal(u.x,.49);});
test('hostile barrier remains solid',()=>{const {u}=run('ally',1,.02,.49,.5,{}, {isBarrier:true});assert.equal(u.x,.49);});
test('friendly barrier remains traversable',()=>{const {u}=run('ally',1,.02,.49,.5,{}, {team:'ally',isBarrier:true});assert.ok(u.x>.5);});
