'use strict';
const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),crypto=require('crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]);a.equal(sha(raw),'375607be52fe4f107eccdddfabe5d8e2e64d439f8d10175416cdf740e7290a21');
const orig='w.confirmed=true;w.uid=v.uid;w.x=v.x;w.at=elapsed;w.d=d;w.root=root;';
const edit=orig+'\n if(d>0||root)w.f.x1=v.x;';const pos=raw.indexOf(orig);a(pos>=0&&pos===raw.lastIndexOf(orig));
const candidate=crypto.createHash('sha256').update(raw.subarray(0,pos)).update(edit).update(raw.subarray(pos+Buffer.byteLength(orig))).digest('hex');
function cut(p,q,tail=0){let i=raw.indexOf(p),j=raw.indexOf(q,i+Buffer.byteLength(p));a(i>=0&&j>i);return raw.subarray(i,j+tail).toString();}
function fn(n,tail='\n}',len=2){return cut('function '+n+'(',tail,len);}
const base=[cut('const AFP298_META =','(function(){const P=afp296Preload'),cut('function af285Emit(k,u,o){','/* ---- yetenek akışı'),fn('af285ResetBattleEffects'),cut('const afM49Kind=','function afM49Motion'),fn('afM49Confirm'),cut('  for(let i=af285Fx.length-1;i>=0;i--){','  if(!playing||!af285Sim())')].join('\n');
const prune=base.slice(base.indexOf('  for(let i=af285Fx.length-1;i>=0;i--)'));
const seq=base.slice(0,-prune.length);a.equal(seq.split(orig).length,2);
const declarations='const afM41RingByCast=new WeakMap(),afM41RingBySheet=new WeakMap();';
const regs={root:'afn_firtina_baglayici',mage:'af37_ates_buyucusu',other:'af37_ates_elementali'};
function run(fix,team,cap,exit){
 const fns=new Proxy({}, {get:(_,k)=>k==='drawImage'?()=>{}:()=>{}});
 const c={AF285_CAST:2,af285BeginCast(u){u._af285S=2;},af285Impact(u,d,c){c.done=true;},
 AF285_VFX:{chain_hop(){},label(){}},AF285_DEFS:Object.fromEntries(Object.values(regs).map(k=>[k,{}])),AF285_LATER:[],AF285_POOLS:[],AF285_SOULS:[],AF285_PULLS:[],AF285_CLOCKS:[],afM30GroundContacts:[],
 af285Fx:[],af285FxSeq:0,elapsed:5,LOW_POWER_DEVICE:cap===20,af310RamLabelOwners:new WeakMap(),AFP298_SHEETS:[],Image:class{complete=true;naturalWidth=256;naturalHeight=256;},afA09GlyphFX:new WeakMap(),
 afM52Reset(){},ctx:fns,af285At:(l,x)=>({x:800*x,y:100+l*50,px:40})};
 for(const n of ['afV310QuakeQueue','afV310FrostWaves','afV310Needles','afV310WallFx','afV310SealShapes','afV310ObeliskMarks','afV310Fractures','afV310Eagles','afV310Horns','afV310EchoVfx'])c[n]=[];
 const source=fix?seq.replace(orig,()=>edit):seq;
 vm.createContext(c);vm.runInContext(declarations+'\n'+source+'\n;globalThis.markM41=(state)=>afM41RingByCast.set(state,{x:.61,lane:2});globalThis.exactPrune=()=>{'+prune+'};globalThis.key=(f)=>afM49FX.get(f);',c);
 const mage={heroType:regs.mage,team,lane:1,x:.43,hp:100},u={heroType:regs.root,team,lane:0,x:.41,hp:100},other={heroType:regs.other,team,lane:1,x:.44,hp:100};
 const subTeam=team==='ally'?'enemy':'ally';
 const targetA={uid:17,team:subTeam,lane:0,x:.54,hp:100},targetB={uid:29,team:subTeam,lane:0,x:.68,hp:80},targetC={uid:37,team:subTeam,lane:0,x:.70,hp:80};
 for(let i=0;i<cap-4;i++)c.af285Emit('label',other,{life:3,a:i});
 const wa=c.afM49Cue(u,{},u.x,.50,0,1);
 const cam={t:{x:.55,hp:100,lane:1},lane:1,data:{}};c.markM41(cam);c.af285Impact(mage,{},cam);const mageA=c.af285Fx.at(-1);
 const wb=c.afM49Cue(u,{},u.x,.60,0,2);
 const cab={t:{x:.66,hp:100,lane:1},lane:1,data:{}};c.af285Impact(mage,{},cab);const mageB=c.af285Fx.at(-1);
 const before=JSON.parse(JSON.stringify(c.af285NetFx())),seqBefore=c.af285FxSeq;
 a.equal(mageA.x0,.61);a.equal(mageA.lane,2);a.equal(mageB.x0,.66);a.equal(mageB.lane,1);
 c.elapsed=5.12;c.afM49Confirm(wa,targetA,25,false);a.equal(c.af285FxSeq,seqBefore);a.equal(c.key(wa.f).uid,17);a.equal(c.key(wb.f).uid,undefined);
 const between=JSON.parse(JSON.stringify(c.af285NetFx()));
 a.equal(between.find(f=>f.id===wb.f.id).x1,.60);
 c.afM49Confirm(wb,targetB,0,true);a.equal(c.af285FxSeq,seqBefore);a.equal(c.key(wb.f).uid,29);
 const wc=c.afM49Cue(u,{},u.x,.65,0,3);c.afM49Confirm(wc,targetC,0,false);
 const after=JSON.parse(JSON.stringify(c.af285NetFx())),queuedBefore=c.af285Fx.map(x=>x.id),nextId=c.af285FxSeq;
 a.equal(after.find(f=>f.id===wc.f.id).x1,.65);
 if(exit==='reset')c.af285ResetBattleEffects();
 if(exit==='prune'){c.elapsed=5.60;c.exactPrune();}
 if(exit==='evict')for(let i=0;i<cap;i++)c.af285Emit('label',other,{life:3});
 const ended=JSON.parse(JSON.stringify(c.af285NetFx())),afterIds=Array.from(c.af285Fx,f=>f.id);
 if(exit==='reset'){a.equal(afterIds.length,0);a.equal(ended.length,0);}
 if(exit==='prune'){a(afterIds.includes(mageA.id));a(afterIds.includes(mageB.id));a(!afterIds.includes(wa.f.id)&&!afterIds.includes(wb.f.id)&&!afterIds.includes(wc.f.id));}
 if(exit==='evict'){a.equal(afterIds.length,cap);a(afterIds.every(x=>x>nextId));}
 return {team,cap,exit,before,between,after,ended,queuedBefore,afterIds,ids:[wa.f.id,wb.f.id,wc.f.id],targetIds:[wa.uid,wb.uid,wc.uid]};
}
const rows=[];
for(const cap of [20,40])for(const team of ['ally','enemy'])for(const exit of ['reset','prune','evict']){
 const stock=run(false,team,cap,exit),next=run(true,team,cap,exit);a.deepEqual(stock.before,next.before);
 for(const k of ['ended','queuedBefore','afterIds','ids','targetIds'])a.deepEqual(stock[k],next[k]);
 for(const [when,expected] of [['between',new Map([[stock.ids[0],.54]])],['after',new Map([[stock.ids[0],.54],[stock.ids[1],.68]])]]){
   const got=stock[when].map(f=>expected.has(f.id)?{...f,x1:expected.get(f.id)}:f);
   a.deepEqual(got,next[when]);
 }
 rows.push({stock,next});
}
console.log(JSON.stringify({base:sha(raw),candidate,runs:rows.length,rows},null,2));
