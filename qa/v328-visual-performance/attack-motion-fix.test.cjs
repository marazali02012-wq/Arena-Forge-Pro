'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const {patch,functionSlice,WALKERS}=require('./attack-motion-fix.cjs');
const a=fs.readFileSync(process.argv[2]),b=fs.readFileSync(process.argv[3]);assert(patch(a).out.equals(b));assert.throws(()=>patch(Buffer.from('wrong')));
let tests=0;const srcA=a.toString("utf8"),srcB=b.toString("utf8");const sections=new Map([[a,new Map([...WALKERS,"af318SkinDraw"].map(n=>[n,functionSlice(srcA,n)]))],[b,new Map([...WALKERS,"af318SkinDraw"].map(n=>[n,functionSlice(srcB,n)]))]]);
function walker(raw,name,scenario,dir){
 const n=name.match(/\d+/)[0],prefix='afA'+n;
 const audit=new WeakMap(),state=new WeakMap();let calls=0;
 const ctx={save(){},restore(){},translate(){},scale(){},drawImage(){calls++},globalAlpha:1};
 const u={hp:100,x:.4,lane:1,team:dir===1?'ally':'enemy',heroType:'test',attackPeriod:1,facingDir:dir};
 const env={Math,Number,Infinity,WeakMap,ctx,window:{['__A'+n+'Audit']:audit},elapsed:1,units:[u],af321Mode:'2d',af321Ready:()=>({meta:{base:100,b:{y:0}}}),af321Scale:()=>1,AF321:{queueLength:()=>0},af316FlushLaneDepth(){},afFL3:()=>false,af285PoseOf:()=>null,afWK:{draw:()=>false},afA07IceContact:new WeakMap(),af321Heals:[],AF285_WIND:1,AF285_CAST:2,[prefix+'Sprite']:{complete:true,naturalWidth:1536},[prefix+'State']:state,[prefix+'Bounds']:Array.from({length:24},()=>[1,1,100,230])};
 const draw=vm.runInNewContext('('+sections.get(raw).get(name)+')',env);
 const render=()=>{assert.equal(draw(u,{kind:'test',cls:'soldier',blue:true},{},100,100,50,1),true);assert(calls>0);return audit.get(u).key;};
 render();env.elapsed=1.04;
 if(scenario!=='stationary'&&scenario!=='lane')u.x+=dir*.003;
 if(scenario==='lane'){u.lane=2;u.x+=dir*.003;}
 if(scenario!=='walk'&&scenario!=='repeat')u.hp-=1;
 if(scenario==='contact')u['_afA'+n+'ContactAt']=env.elapsed;
 if(scenario==='wind'){u._af290WindAt=1;u._af290WindEnd=1.2;}
 if(scenario==='special'){env.af285PoseOf=()=>({s:1,p:.4});}
 let first=render();if(scenario==='repeat')return [first,render()];return first;
}
for(const name of WALKERS)for(const dir of [1,-1]){
 for(const scenario of ['moving-hurt','stationary','lane','contact','wind','walk','repeat']){
 const old=walker(a,name,scenario,dir),now=walker(b,name,scenario,dir);
 if(scenario==='moving-hurt'){assert.equal(old,'hurt');assert.equal(now,'walk');}
 else if(scenario==='repeat'){assert.deepEqual(old,['walk','idle']);assert.deepEqual(now,['walk','walk']);}
 else{assert.deepEqual(now,old);assert.equal(now,({stationary:'hurt',lane:'hurt',contact:'normal',wind:'normal',walk:'walk'})[scenario]);}
 tests++;
 }
 if(name!=='afA13Draw'){assert.equal(walker(b,name,'special',dir),name==='afA14Draw'?'guard':'special');assert.equal(walker(a,name,'special',dir),walker(b,name,'special',dir));tests++;}
}
function skin(raw,scenario){
 let painted=0;const K={mesh:{},img:{complete:true},rig:{}},u={hp:1,lane:1,_afHits:2,_af321:{p:0,lastT:1}},V=[1,0,0,1,10,10];
 const old={K,hits:2,scale:1,lane:1,tick:1,time:10,q:1,canvas:{},x0:0,y0:0};
 if(scenario==='hit')old.hits=1;if(scenario==='turn')old.scale=-1;if(scenario==='lane')old.lane=0;if(scenario==='refresh')old.hits=1;
 const cache=new WeakMap([[u,old]]);if(scenario==='cold')cache.delete(u);
 const env={Math,Number,performance:{now:()=>20},af318SkinCache:cache,afSkinTurn:{},af318SkinMade:4,af318SkinBudgetStart:0,afSkinWait:0,afSkinNext:null,diag:{},af318SkinBake:()=>({K,q:1,canvas:{},x0:0,y0:0,time:20}),afSkinAnkle:()=>0};
 if(scenario==='refresh'){env.afSkinTurn=null;env.af318SkinMade=0;}
 const ctx={save(){},restore(){},translate(){},scale(){},drawImage(){painted++},globalAlpha:1,shadowBlur:0};
 const draw=vm.runInNewContext('('+sections.get(raw).get('af318SkinDraw')+')',env);
 return [draw(ctx,K,[],V,1,null,null,u,null),painted];
}
for(const scenario of ['hit','turn','lane','refresh','same','cold']){
 const old=skin(a,scenario),now=skin(b,scenario);
 if(['hit','turn','lane'].includes(scenario)){assert.deepEqual(old,[true,1]);assert.deepEqual(now,[false,0]);}
 else assert.deepEqual(now,old);
 tests++;
}
console.log(JSON.stringify({tests,scope:'actual extracted functions, mocked renderer/state; no native FPS or pixel acceptance'}));
