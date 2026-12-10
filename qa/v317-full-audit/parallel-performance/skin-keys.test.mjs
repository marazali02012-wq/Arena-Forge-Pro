import fs from 'node:fs';
import assert from 'node:assert/strict';
const src=fs.readFileSync(process.argv[2],'utf8');
const variant=process.argv[3]; const fixed=variant==='fixed';
const pull=(a,b)=>{const i=src.indexOf(a);assert(i>=0);const j=src.indexOf(b,i+1);assert(j>i);return src.slice(i,j)};
const draw=pull('function af318SkinDraw(', '/* Emergency 2D fallback');
const setup=pull('let af318SkinBudgetStart=0,af318SkinMade=0','function af318SkinTexture(');
const compile=new Function('performance','af318SkinCache','af318SkinBake','diag','window',setup+draw+'return {draw:af318SkinDraw,begin:af318SkinBegin};');
function drive(tick,cost,rotation=0){
 let now=0, diag={}, frame=0, builds=0, touched=new Set();
 const ctx={save(){},restore(){},translate(){},scale(){},drawImage(){}};
 const keys=Array.from({length:24},()=>({})),K={mesh:{},img:{complete:true}};
 const api=compile({now:()=>now},new WeakMap(),k=>{builds++;now+=cost;return {K:k,time:now,canvas:{},q:1,x0:0,y0:0}},diag,{});
 const per=[];
 for(frame=0;frame<30;frame++){
  now=frame*tick; builds=0;api.begin();
  for(let i=0;i<keys.length;i++){const j=(i+frame*rotation)%keys.length;if(api.draw(ctx,K,[],[1,0,0,1,0,0],1,null,null,keys[j],null))touched.add(j);}
  per.push(builds);
 }
 assert(Math.max(...per)<=4);
 if(cost>=7)assert(Math.max(...per)<=1);
 return {tick,cost,rotation,distinct:touched.size,per,diag};
}
const result=[drive(50,0),drive(50,8),drive(16.667,0),...([1,2,3,4,6,8,12,20,23].map(n=>drive(50,0,n)))];
console.log(JSON.stringify(result));
if(fixed){
 for(const r of result)assert.equal(r.distinct,24,'not all visible mesh keys got a first bake');
}else if(variant==='ordinal'){
 assert.equal(result.find(x=>x.rotation===20).distinct,4,'ordinal RED exposed by reordered keys');
}else{
 assert.equal(result[0].distinct,4,'expected exact V320 RED');
 assert.equal(result[1].distinct,2,'expected exact V320 with time budget RED');
}
