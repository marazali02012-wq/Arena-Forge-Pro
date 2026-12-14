'use strict';
const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]),m=JSON.parse(fs.readFileSync(process.argv[3])),plan=JSON.parse(fs.readFileSync(process.argv[4])),fixture=JSON.parse(fs.readFileSync(process.argv[5]));
a.equal(sha(raw),m.base);a.equal(m.base,plan.base);
let spans=[];for(const g of m.groups)for(const [p,q] of g.edits){const old=Buffer.from(p),out=Buffer.from(q),i=raw.indexOf(old);a(i>=0&&i===raw.lastIndexOf(old));spans.push({i,j:i+old.length,out});}
spans.sort((a,b)=>a.i-b.i);
const digest=crypto.createHash('sha256');let cur=0,delta=0;
for(const e of spans){a(e.i>=cur);digest.update(raw.subarray(cur,e.i)).update(e.out);delta+=e.out.length-(e.j-e.i);cur=e.j;}
digest.update(raw.subarray(cur));a.equal(digest.digest('hex'),plan.sha256);a.equal(raw.length+delta,plan.bytes);
function clip(first,last){const p=raw.indexOf(first),q=raw.indexOf(last,p+Buffer.byteLength(first));a(p>=0&&q>p);let from=p,parts=[];for(const e of spans.filter(e=>e.i>=p&&e.j<=q)){parts.push(raw.subarray(from,e.i),e.out);from=e.j;}parts.push(raw.subarray(from,q));return Buffer.concat(parts).toString();}
const eff=clip('const AFP298_IMG = [];','(function(){const P=afp296Preload');
a.equal(eff,fixture.effect);
const mete=clip('const AFP298_META =','const AFP298_IMG');
const fx=clip('function af285Emit(k,u,o){','/* ---- yetenek akışı');
const controls=['af37_ates_buyucusu','afn_sedef_pervane','af37_ates_elementali','af37_altin_muhafiz'];
const profiles={23:['afn_kehribar_sovalye',6],56:['afn_mantar_davulcusu',34],9:['af37_cuce_savasci',8]};
const config=['const afM23CoverReceipt=new WeakSet();','const afM56TempoReceipt=new WeakSet();','const afM09HammerContact=new WeakMap();','const afM41RingByCast=new WeakMap(),afM41RingBySheet=new WeakMap();'].map(marker=>{a(raw.includes(marker)||spans.some(z=>z.out.includes(marker)));return marker;}).join('\n');
const cases=[];
function run(cap,side,order){
 let images=0;
 const all=[...Object.values(profiles).map(p=>p[0]),...controls];
 const c={AF285_CAST:2,af285BeginCast(u){u._af285S=2;},af285Impact(u,d,state){state.done=true;},AF285_VFX:{label(){}},AF285_DEFS:Object.fromEntries(all.map(k=>[k,{}])),LOW_POWER_DEVICE:cap===20,af285Fx:[],af285FxSeq:0,elapsed:5,af310RamLabelOwners:new WeakMap(),AFP298_SHEETS:[],Image:class{complete=true;naturalWidth=256;naturalHeight=256;constructor(){images++;}},afA09GlyphFX:new WeakMap(),af285At:(l,x)=>({x:x*800,y:100+l*50,px:50})};
 vm.createContext(c);vm.runInContext(config+'\n'+mete+'\n'+fx+'\n'+eff+'\n;globalThis.mark=(id,c)=>{if(id===23)afM23CoverReceipt.add(c);if(id===56)afM56TempoReceipt.add(c);if(id===9)afM09HammerContact.set(c,{lane:2,x:.56});};',c);
 const filler={heroType:controls[2],team:side,lane:0,x:.25,hp:100};
 for(let i=0;i<cap;i++)c.af285Emit('label',filler,{life:10,a:i});
 let expected=c.af285Fx.slice(),n=cap, log=[];
 for(const valid of [false,true,false,true])for(const actor of order){
   const [heroType,sheet]=profiles[actor],u={heroType,team:side,lane:1,x:.42,hp:100},v={team:side==='ally'?'enemy':'ally',lane:1,x:.5,hp:100};
   const state={t:v,lane:2,x:.5,data:{launchX:.58}},imageBefore=images;
   if(valid)c.mark(actor,state);
   const before=JSON.stringify(c.af285Fx);
   u._af285C=state;c.af285BeginCast(u,{});a.equal(JSON.stringify(c.af285Fx),before);
   c.af285Impact(u,{},state);const once=c.af285FxSeq;c.af285Impact(u,{},state);a.equal(c.af285FxSeq,once);
   if(!valid){a.equal(c.af285FxSeq,n);a.equal(JSON.stringify(c.af285Fx),before);a.equal(images-imageBefore,actor===9&&n===cap?1:0);}
   else {
    n++;a.equal(c.af285FxSeq,n);
    const newFx=c.af285Fx.at(-1);a.equal(newFx.id,n);a.equal(newFx.a,sheet);
    a.equal(newFx.x0,actor===9?.56:actor===56?.58:.42);a.equal(newFx.lane,actor===23?1:2);
    expected.shift();expected.push(newFx);
   }
   a.equal(c.af285Fx.length,cap);for(let i=0;i<expected.length;i++)a.equal(c.af285Fx[i],expected[i]);
   log.push({actor,valid,tail:c.af285Fx.at(-1).id});
 }
 const capNet=Math.min(24,cap),saved=c.af285NetFx();
 a.deepEqual(Array.from(saved,v=>v.id),Array.from(expected.slice(-capNet),v=>v.id));a.equal(saved.length,capNet);
 const mirrors=Array.from(saved,v=>[v.id,v.a,v.lane,v.x0,v.team]);c.af285ApplyNetFx(saved);
 a.deepEqual(Array.from(c.af285Fx,v=>[v.id,v.a,v.lane,+(1-v.x0).toFixed(8),v.team==='ally'?'enemy':'ally']),mirrors.map(v=>[...v.slice(0,3),+v[3].toFixed(8),v[4]]));
 return {cap,side,order,log,sentIds:Array.from(saved,v=>v.id),remainingLabelIds:expected.filter(f=>f.k==='label').map(f=>f.id),images};
}
const orders=[[23,56,9],[23,9,56],[56,23,9],[56,9,23],[9,23,56],[9,56,23]];
for(const cap of [20,40])for(const side of ['ally','enemy'])for(const order of orders)cases.push(run(cap,side,order));
console.log(JSON.stringify({sha:plan.sha256,fixture:sha(eff),runs:cases.length,validEmits:cases.length*6,rejectedEmits:cases.length*6,wrongHookControls:cases.length*12,cases},null,2));
