'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(process.env.AFP_HTML||'app/src/main/assets/www/index.html','utf8');
const a=html.indexOf('function af285PoseEnv(u,env){'),b=html.indexOf('window.__AF285Pose=function(u){',a);
assert.ok(a>=0&&b>a);
const ctx=vm.createContext({elapsed:0,af285PoseOf:u=>u.special||null,laneX:x=>x,AF285_WIND:1,AF285_CAST:2});
vm.runInContext(html.slice(a,b),ctx);
function pose(id,p,opts={}){ctx.elapsed=10+p;const u={heroType:id,_af290WindAt:10,_af290WindEnd:11,x:.5,...opts.unit};const env={eng:false,stun:false,lunge:.2,...opts.env};const old=JSON.stringify(u);ctx.af285PoseEnv(u,env);assert.equal(JSON.stringify(u),old);return env;}
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-8,a+' != '+b);
for(const [id,quarter] of [['af37_kilicli_asker',-.8453125],['af37_agir_zirhli',-.938125],['af37_orman_okcu',-.566875]])test(id+' distinct wind-up curve',()=>{close(pose(id,.25).dbg.tau,quarter);close(pose(id,0).dbg.tau,-1);let old=-1;for(let i=1;i<100;i++){const t=pose(id,i/100).dbg.tau;assert.ok(t>=old&&t<0);old=t;}assert.ok(old>-.04);});
test('other card original pose remains',()=>close(pose('af37_buz_sovalyesi',.25).dbg.tau,-.7525));
test('stun original handling preserved',()=>close(pose('af37_kilicli_asker',.25,{env:{stun:true}}).dbg.tau,-.7525));
test('special attack retains its authored pose',()=>{const env=pose('af37_kilicli_asker',.25,{unit:{special:{pose:{tau:.37},s:2,p:.4}}});close(env.dbg.tau,.37);assert.equal(env.lunge,0);});
test('no active attack windup gives no override',()=>assert.equal(pose('af37_kilicli_asker',.25,{unit:{_af290WindEnd:0}}).dbg,undefined));
