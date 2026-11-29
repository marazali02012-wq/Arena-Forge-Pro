'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(process.env.AFP_HTML||'app/src/main/assets/www/index.html','utf8');
const section=(a,b)=>{const i=src.indexOf(a),j=src.indexOf(b,i+1);assert.ok(i>=0&&j>i,a);return src.slice(i,j);};
function harness(){
 const u={heroType:'af37_kilicli_asker',hp:112,atk:23,x:.42,team:'ally',lane:1},p={...u,x:.43},t={hp:1000,x:.49,team:'enemy',lane:1},fx=[],damage=[],later=[];
 const c=vm.createContext({AF285_DEFS:{},AF285_VFX:{},AF285_WIND:1,AF285_CAST:2,AF285_REC:3,elapsed:10,playing:true,units:[u,p,t],laneX:x=>x,af285PoseOf:u=>u.testPose||null,af285ValidTarget:(a,b)=>b.hp>0,af285Partner:()=>p,af285Free:()=>true,unitAttackRange:()=>.066,af285Dmg:(a,b,n)=>{damage.push({source:a,amount:n,time:c.elapsed});b.hp-=n;return n;},af285Emit:(k,a,o)=>fx.push({k,team:a.team,time:c.elapsed,...o}),af285Later:(d,fn)=>later.push({d,fn})});
 vm.runInContext(section('function af285PoseEnv(u,env){','window.__AF285Pose=function(u){'),c);
 vm.runInContext(section('AF285_DEFS.af37_kilicli_asker={','\nfor(const type of Object.keys(AF285_DEFS))'),c);
 return {c,u,p,t,fx,damage,later,def:c.AF285_DEFS.af37_kilicli_asker};
}
test('normal M01 windup is eased, other cards unchanged',()=>{const {c,u}=harness();c.elapsed=10.25;Object.assign(u,{_af290WindAt:10,_af290WindEnd:11});let env={eng:false,lunge:.4,stun:false};c.af285PoseEnv(u,env);assert.ok(Math.abs(env.dbg.tau-(-.8453125))<1e-8);assert.ok(env.lunge<=.12);u.heroType='af37_agir_zirhli';env={eng:false,lunge:.4,stun:false};c.af285PoseEnv(u,env);assert.ok(Math.abs(env.dbg.tau-(-.7525))<1e-8);assert.equal(env.lunge,.4);});
test('M01 special cast reaches strike at the existing .85 hit phase',()=>{const {def,u}=harness();assert.equal(def.hit,.85);assert.ok(def.pose(2,.5,u).tau<0);assert.ok(Math.abs(def.pose(2,.85,u).tau)<1e-8);assert.ok(def.pose(3,1,u).tau===1);});
test('both real damage callbacks produce sword effects and partner pose',()=>{const {c,u,p,t,fx,damage,later,def}=harness();def.impact(u,{t});assert.equal(damage.length,1);assert.equal(later.length,1);assert.equal(later[0].d,.10);assert.equal(fx[0].k,'af310_m01_cut');c.elapsed=10.1;later[0].fn();assert.equal(damage.length,2);assert.equal(fx[1].k,'af310_m01_cut');assert.equal(p._af310M01AssistAt,10.1);const env={stun:false,lunge:.4};c.af285PoseEnv(p,env);assert.equal(env.dbg.tau,0);assert.equal(env.lunge,0);c.elapsed=10.5;const end={stun:false,lunge:.4};c.af285PoseEnv(p,end);assert.equal(end.dbg,undefined);});
test('damage values and actual callback separation unchanged',()=>{const {c,u,p,t,damage,later,def}=harness();def.impact(u,{t});c.elapsed=10.1;later[0].fn();assert.deepEqual(damage.map(x=>[x.amount,x.time]),[[23*.65,10],[23*.48,10.1]]);assert.equal(damage[0].source,u);assert.equal(damage[1].source,p);});
test('invalid second target does not cause extra damage or visual event',()=>{const {c,u,t,fx,damage,later,def}=harness();def.impact(u,{t});t.hp=0;c.elapsed=10.1;later[0].fn();assert.equal(damage.length,1);assert.equal(fx.length,1);});
test('non-M01 partner keeps existing animation flag and no M01 pose tag',()=>{const {c,u,p,t,later,def}=harness();p.heroType='af37_agir_zirhli';def.impact(u,{t});c.elapsed=10.1;later[0].fn();assert.equal(p.attackAnim,.2);assert.equal(p._af310M01AssistAt,undefined);});
