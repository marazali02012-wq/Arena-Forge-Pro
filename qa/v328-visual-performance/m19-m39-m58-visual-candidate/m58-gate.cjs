'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict');
const {old,new:next}=require('./edit.cjs'), source=fs.readFileSync('v328-next-m58/actual.js','utf8');
const pre=fs.readFileSync('v328-m54-target/trace.cjs','utf8').split('const harness=`')[1].split('function run(')[0]
.replace(/^const geometry=.*;$/m,'')
.replace('af285Lite=()=>false','af285Lite=()=>lite').replace('let units=[]','let lite,units=[]')
.replace('afM58Hit=()=>{},afM58Kind=\'afn_gece_yirticisi\',afM58Hold=()=>{},','');
const setup=`
const AF285_IDLE=0,AFP177_KUL='unused';
let releases=[];
const burst=(...args)=>releases.push(args),af327DealDamage=()=>{throw Error('Unexpected stomach damage')};
function run(w,d,l,low,mode){
 W=w;lite=low;elapsed=1;af285Fx=[];AF285_PULLS.length=0;afM58Bites=[];afM58Captive=new WeakMap();releases=[];
 const team=d===1?'ally':'enemy',u={uid:1,heroType:afM58Kind,x:.5,lane:l,team,hp:170,maxHp:170,atk:50};
 const t={uid:11,heroType:'dummy',x:.5+d*.16,lane:l,team:team==='ally'?'enemy':'ally',hp:100,maxHp:100};
 units=[u,t];const def=AF285_DEFS[afM58Kind];af285Begin(u,def,def.plan(u));
 elapsed=u._af285B;af285BeginCast(u,def);const c=u._af285C;
 elapsed=c.hitAt;af285Impact(u,def,c);af285Phase(u,AF285_REC,def.rec);
 const snap=()=>{draws=[];const rows=afM58Draw();return {rows,draws:draws.slice()};};
 const start=snap(), p=AF285_PULLS[0];
 elapsed=p.end+1e-5;af285PullStep();const at=elapsed;
 const bite=snap(), held=!!u._afp177Held&&t._afp177CaptiveBy===u, hp=t.hp;
 afp177Step(0);elapsed=at+.30;u._vis={x:w*.5,y:120+l*45,px:40};const hold=snap();
 if(mode==='dead-owner')u.hp=0;
 if(mode==='dead-target')t.hp=0;
 if(mode==='removed-owner')units=[t];
 if(mode==='removed-target')units=[u];
 if(mode==='timeout')elapsed=t._afp177CaptiveUntil;
 if(mode==='manual')afp177Release(u);
 const beforeClean=snap();afp177Step(0);const after=snap();afp177Step(0);
 return {start,bite,hold,beforeClean,after,hp,held,releases,cleared:!u._afp177Held&&!t._afp177CaptiveBy&&!t._afp177CaptiveUntil,tX:t.x};
}`;
const C=[source,source.replace(old,next)].map(s=>{const c=vm.createContext({console});vm.runInContext(pre+setup+s,c);return c;});
let n=0,max=0,mirror=0;const samples=[];
for(const w of [740,800])for(const l of [0,1,2])for(const lo of [false,true])for(const mode of ['manual','dead-owner','dead-target','removed-owner','removed-target','timeout']){
 const vals=C.map(c=>[1,-1].map(d=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${d},${l},${lo},'${mode}')`,c)))));
 for(const [i,arr] of vals.entries()){
  const [blue,red]=arr;for(const r of arr){a(r.held);a.equal(r.hp,69);a.equal(r.start.rows[0][0],'pull');a.equal(r.bite.rows[0][0],'bite');a.equal(r.hold.rows[0][0],'hold');a(r.cleared);a.equal(r.after.draws.length,0);
   a.equal(r.releases.length,['dead-target','removed-target'].includes(mode)?0:1);}
  a.equal(blue.hold.draws.length,red.hold.draws.length);a(blue.hold.draws.length>0);
  for(const [j,[x,y]] of blue.hold.draws.entries()){const [rx,ry]=red.hold.draws[j];a(Math.abs(y-ry)<1e-8);const e=Math.abs(x+rx-w);if(i){a(e<1e-8);mirror++;}else {a(Math.abs(e-10.4)<1e-8);max=Math.max(max,e);}}
 }
 a.deepEqual(vals[0][0],vals[1][0]);
 const red0=vals[0][1],red1=vals[1][1];for(const k of ['start','bite','after','hp','held','releases','cleared','tX'])a.deepEqual(red0[k],red1[k]);n++;
 if(w===740&&l===1&&!lo)samples.push({mode,blue:vals[0][0].hold.draws[0],redBefore:red0.hold.draws[0],redAfter:red1.hold.draws[0],releases:red1.releases.length});
}
console.log(JSON.stringify({pairedCases:n,maxBaselineMirrorError:max,checkedCandidatePrimitives:mirror,samples,scope:'actual M58 pull/bite/hold and afp177Step/afp177Release, mock Canvas and game dependencies; no live/native'},null,2));
