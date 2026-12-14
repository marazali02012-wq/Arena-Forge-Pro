'use strict';
const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]);a.equal(sha(raw),'97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8');
function clip(first,last){const p=raw.indexOf(first),q=raw.indexOf(last,p+Buffer.byteLength(first));a(p>=0&&q>p);return raw.subarray(p,q).toString();}
const eff=clip('const AFP298_IMG = [];','(function(){const P=afp296Preload');
const mete=clip('const AFP298_META =','const AFP298_IMG');
const fx=clip('function af285Emit(k,u,o){','/* ---- yetenek akışı');
const controls=['af37_ates_buyucusu','afn_sedef_pervane','af37_ates_elementali','af37_altin_muhafiz'];
const profiles={23:['afn_kehribar_sovalye',6],56:['afn_mantar_davulcusu',34],9:['af37_cuce_savasci',8]};
const config=['const afM23CoverReceipt=new WeakSet();','const afM56TempoReceipt=new WeakSet();','const afM09HammerContact=new WeakMap();','const afM41RingByCast=new WeakMap(),afM41RingBySheet=new WeakMap();'].map(marker=>{a(raw.includes(marker));return marker;}).join('\n');

const orig="if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring)afM41RingBySheet.set(f,ring);}";
const update="if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring){f.lane=ring.lane;f.x0=ring.x;afM41RingBySheet.set(f,ring);}}";
const pos=raw.indexOf(orig);a(pos>=0&&pos===raw.lastIndexOf(orig));
const candidate=crypto.createHash('sha256').update(raw.subarray(0,pos)).update(update).update(raw.subarray(pos+Buffer.byteLength(orig))).digest('hex');a.equal(candidate,'375607be52fe4f107eccdddfabe5d8e2e64d439f8d10175416cdf740e7290a21');
const remedy=eff.replace(orig,()=>update);a.equal(remedy.replace(update,()=>orig),eff);
const cases=[];
function run(initial,side,L,fix){
 const all=[...Object.values(profiles).map(p=>p[0]),...controls];
 const draw=[];let current;
 const ctx={save(){},restore(){},translate(x,y){current={x,y}},scale(){},drawImage(im,...data){draw.push({...current,data});}};
 const c={ctx,AF285_CAST:2,af285BeginCast(u){u._af285S=2;},af285Impact(u,d,state){state.done=true;},AF285_VFX:{label(){}},AF285_DEFS:Object.fromEntries(all.map(k=>[k,{}])),LOW_POWER_DEVICE:false,af285Fx:[],af285FxSeq:0,elapsed:5,af310RamLabelOwners:new WeakMap(),AFP298_SHEETS:[],Image:class{complete=true;naturalWidth=256;naturalHeight=256;},afA09GlyphFX:new WeakMap(),af285At:(l,x)=>({x:x*800,y:100+l*50,px:35+l*4})};
 vm.createContext(c);vm.runInContext(config+'\n'+mete+'\n'+fx+'\n'+(fix?remedy:eff)+'\n;globalThis.mark=(id,c)=>{if(id===23)afM23CoverReceipt.add(c);if(id===56)afM56TempoReceipt.add(c);if(id===9)afM09HammerContact.set(c,{lane:2,x:.56});if(id===41)afM41RingByCast.set(c,{lane:2,x:.64});};',c);
 const filler={heroType:controls[2],team:side,lane:0,x:.25,hp:100};
 for(let i=0;i<initial;i++)c.af285Emit('label',filler,{life:10,a:i});
 let expected=Array.from(c.af285Fx),n=initial, log=[],ringIds=[];
 function track(newFx){if(expected.length===40)expected.shift();expected.push(newFx);}
 function assertQueue(){a.equal(c.af285Fx.length,expected.length);for(let i=0;i<expected.length;i++)a.equal(c.af285Fx[i],expected[i]);}
 // Three cue kinds interspersed with regular FX; valid M41 at start and near end.
 const flow=[[41,true],[23,false],[56,true],[9,false],['label',true],[23,true],[41,false],[56,false],[9,true],...Array.from({length:L},(_,i)=>i%7===1?[9,false]:['label',true]),[56,true],[41,true],[23,true],[56,false],[9,true],['label',true],[23,false]];
 for(const [actor,valid] of flow){
   const id=actor===41?controls[0]:profiles[actor]?.[0];
   const before=JSON.stringify(c.af285Fx);
   if(actor==='label'){
      c.af285Emit('label',filler,{life:2.25,a:123});n++;track(c.af285Fx.at(-1));assertQueue();continue;
   }
   const u={heroType:id,team:side,lane:1,x:.42,hp:100},v={team:side==='ally'?'enemy':'ally',lane:1,x:.50,hp:100};
   const state={t:v,lane:2,x:.5,data:{launchX:.58}};if(valid)c.mark(actor,state);
   u._af285C=state;c.af285BeginCast(u,{});a.equal(JSON.stringify(c.af285Fx),before);
   c.af285Impact(u,{},state);const once=c.af285FxSeq;c.af285Impact(u,{},state);a.equal(c.af285FxSeq,once);
   if(!valid&&actor!==41){a.equal(c.af285FxSeq,n);a.equal(JSON.stringify(c.af285Fx),before);}
   else{
      n++; const f=c.af285Fx.at(-1);a.equal(f.id,n);track(f);
      a.equal(f.a,actor===41?4:profiles[actor][1]);
      if(actor===41&&valid){ringIds.push(f.id);a.equal(f.x0,fix?.64:.50);a.equal(f.lane,fix?2:1);draw.length=0;c.AF285_VFX.sheetfx(f,.2);a.equal(draw[0].x,.64*800);}
      if(actor===41&&!valid){a.equal(f.x0,.50);a.equal(f.lane,1);}
   }
   a.equal(c.af285FxSeq,n);assertQueue();log.push([actor,valid,n,c.af285Fx[0].id]);
 }
 const local=JSON.parse(JSON.stringify(c.af285Fx)),net=JSON.parse(JSON.stringify(c.af285NetFx()));a.equal(net.length,24);
 c.af285ApplyNetFx(net);
 const remote={};for(const f of c.af285Fx.filter(f=>ringIds.includes(f.id))){draw.length=0;c.AF285_VFX.sheetfx(f,.2);remote[f.id]=draw.pop();}
 return {initial,side,L,local,net,log,ringIds,remote};
}
const counts={queue:0,dropped:0,retainedCorrections:0,unchangedPayload:0};
for(const initial of [30,40])for(const side of ['ally','enemy'])for(const L of [2,35,62]){
 const stock=run(initial,side,L,false),fix=run(initial,side,L,true);
 a.deepEqual(stock.log,fix.log);a.deepEqual(stock.ringIds,fix.ringIds);a.deepEqual(stock.local.map(f=>f.id),fix.local.map(f=>f.id));a.deepEqual(stock.net.map(f=>f.id),fix.net.map(f=>f.id));
 for(const key of ['local','net'])for(let i=0;i<stock[key].length;i++){
   const f=stock[key][i],z=fix[key][i];if(stock.ringIds.includes(f.id)){a.deepEqual({...f,lane:2,x0:.64},z);if(key==='net')counts.retainedCorrections++;}
   else{a.deepEqual(f,z);counts.unchangedPayload++;}
 }
 for(const id of stock.ringIds){if(stock.remote[id]){a.equal(stock.remote[id].x,400);a.equal(fix.remote[id].x,288);a.notDeepEqual(stock.remote[id].data,fix.remote[id].data);}else{a(!fix.remote[id]);counts.dropped++;}}
 cases.push({stock,fix});counts.queue++;
}
console.log(JSON.stringify({baseline:sha(raw),candidate,reverse:true,counts,cases},null,2));
