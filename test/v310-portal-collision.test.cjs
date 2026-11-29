'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const html=fs.readFileSync(process.env.AFP_HTML||path.join(__dirname,'../app/src/main/assets/www/index.html'),'utf8');
function section(a,b){assert.equal(html.split(a).length,2,'unique '+a);const start=html.indexOf(a),end=html.indexOf(b,start);assert.ok(end>start);return html.slice(start,end);}
const hold=section('function af305HoldLine(u,dt){','function af34055CanCrowdPortal(u,other){');
const march=section('function af331MarchOut(u,step){','var af331Tab=');
const ctx=vm.createContext({units:[],UNIT_MOVE_PACING:1,af305Line:u=>u.team==='ally'?.94:.06,af264Rooted:u=>!!u.rooted,af264Buried:u=>!!u.buried,afp179IsBuried:u=>!!u.oldBuried,af264Hidden:u=>!!u.hidden,requiredUnitGap:()=>.07,unitAttackRange:u=>u.range??.055});
vm.runInContext(hold+'\n'+march,ctx);
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const method of ['hold','march']){
 const dir=team==='ally'?1:-1;
 const start=team==='ally'?.86:.14;
 const rivalX=start+dir*.04;
 function run(overrides={}){const u={team,lane,x:start,hp:100,speed:dir*.1};const v={team:team==='ally'?'enemy':'ally',lane,x:rivalX,hp:100,...overrides};ctx.units=[u,v];if(method==='hold')ctx.af305HoldLine(u,1);else ctx.af331MarchOut(u,dir*.1);return {u,v};}
 test(` ${method}: no normal enemy crossing ${team} lane ${lane}`.trim(),()=>{const {u,v}=run();assert.ok(dir*(u.x-v.x)<0,'crossed enemy at '+u.x);assert.ok(dir*(u.x-start)>=-1e-9,'moved backwards');});
 test(` ${method}: hidden foe remains passable ${team} lane ${lane}`.trim(),()=>{const {u,v}=run({hidden:true});assert.ok(dir*(u.x-v.x)>0);});
 test(` ${method}: defeated foe remains passable ${team} lane ${lane}`.trim(),()=>{const {u,v}=run({hp:0});assert.ok(dir*(u.x-v.x)>0);});
}
test('march can still exit a cleared lane',()=>{const u={team:'ally',lane:1,x:.96,hp:100};ctx.units=[u];ctx.af331MarchOut(u,.1);assert.ok(u.x>1);});
test('portal hold retains friendly crowding',()=>{const u={team:'ally',lane:1,x:.86,hp:100,speed:.1};ctx.units=[u,{team:'ally',lane:1,x:.90,hp:100}];ctx.af305HoldLine(u,1);assert.equal(u.x,.94);});
