// Isolate the real scheduler from pixel costs, with a controlled clock and fake bake.
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2],'utf8');
function block(from,to){
 const a=html.indexOf(from),b=html.indexOf(to,a);
 assert(a>=0&&b>a);
 return html.slice(a,b);
}
let now=0,cost=0,order=[],shift=0;
const ctx={save(){},restore(){},translate(x){shift=x},scale(){},drawImage(){}};
const K={mesh:{},img:{complete:true},rig:{fL:[0,0],fR:[0,0]},Hs:100};
const env={
 performance:{now:()=>now},diag:{},SH:[8,10],clamp:(v,a,b)=>Math.max(a,Math.min(b,v)),
 af318SkinCache:new WeakMap(),af318SkinBake(K,M){
   order.push(M[0]);now+=cost;
   return {K,q:1,time:now};
 }
};
vm.runInNewContext(block('let af318SkinBudgetStart','function af318SkinTexture')+
 block('function af318SkinDraw','/* Emergency 2D fallback'),env);
const units=Array.from({length:12},()=>({lane:0,_af321:{p:0,wW:1,wA:0,lastT:0}}));
function draw(i,scale=1){
 const M=new Float32Array(90); M[0]=i; M[52]=M[64]=-i;
 return env.af318SkinDraw(ctx,K,M,[scale,0,0,1,0,0],1,null,null,units[i]);
}
for(const delay of [0,8]){
 cost=delay;
 const seen=new Set();
 for(let n=0;n<32;n++){
   order=[];now+=60;env.af318SkinBegin();
   units.forEach((u,i)=>{u._af321.lastT+=.06;draw(i)});
   assert(order.length<=(cost?1:4),'budget exceeded');
   order.forEach(i=>seen.add(i));
 }
 assert.equal(seen.size,units.length,'starvation');
}
cost=0;now+=100;env.af318SkinBegin();draw(0);
const key=units[0];
for(const change of [()=>key._afHits=1,()=>key.lane++,()=>{}]){
 order=[];env.af318SkinBegin();change();draw(0,key.lane===1&&env.af318SkinCache.get(key).lane===1?-1:1);
 assert.deepEqual(order,[0]);
 assert.equal(shift,0);
}
console.log('12 units, 4-slot and 1-slot budgets, hit/lane/flip invalidation PASS');
