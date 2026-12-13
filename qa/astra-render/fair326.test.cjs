'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2],'utf8');
function block(from,to){const a=html.indexOf(from),b=html.indexOf(to,a);assert(a>=0&&b>a);return html.slice(a,b)}
const cases=[];
function run(cost,pressure){
 let now=0,order=[],shift=0;
 const ctx={save(){},restore(){},translate(x){shift=x},scale(){},drawImage(){}};
 const K={mesh:{},img:{complete:true},rig:{fL:[0,0],fR:[0,0]},Hs:100};
 const env={performance:{now:()=>now},diag:{},SH:[8,10],clamp:(v,a,b)=>Math.max(a,Math.min(b,v)),af318SkinCache:new WeakMap(),af318SkinBake(K,M){order.push(M[0]);now+=cost;return {K,q:1,time:now}}};
 vm.runInNewContext(block('let af318SkinBudgetStart','function af318SkinTexture')+block('function af318SkinDraw','/* Emergency 2D fallback'),env);
 const units=Array.from({length:12},()=>({lane:0,_af321:{p:0,wW:1,wA:0,lastT:0,sf:.4}}));
 const seen=new Set();let max=0,empty=0;const draws=Array(12).fill(0);
 for(let n=0;n<48;n++){
  order=[];now+=60;env.af318SkinBegin();
  units.forEach((u,i)=>{u._af321.lastT+=.06;u._af321.p=(n*.04)%1;if(pressure&&i<(cost?1:4))u._afHits=n+1;const M=new Float32Array(90);M[0]=i;M[52]=M[64]=-i;draws[i]+=Number(env.af318SkinDraw(ctx,K,M,[1,0,0,1,0,0],1,null,null,u));});
  max=Math.max(max,order.length);empty+=Number(!order.length);order.forEach(i=>seen.add(i));
 }
 assert(max<=(cost?1:4),'budget exceeded');
 cases.push({cost,pressure,seen:[...seen].sort((a,b)=>a-b),max,empty,neverBaked:12-seen.size,draws});
}
for(const cost of [0,8])for(const pressure of [false,true])run(cost,pressure);
console.log(JSON.stringify(cases,null,2));
if(cases.some(x=>x.neverBaked))process.exitCode=1;
