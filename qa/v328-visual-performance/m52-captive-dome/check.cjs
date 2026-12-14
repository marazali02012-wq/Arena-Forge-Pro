'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict');
const {old,new:next}=require('./edit.cjs');
const route=fs.readFileSync(0,'utf8');
const pre=`
const AF285_DEFS={},AF285_VFX={},AF285_CUE={},AF285_WIND=1,AF285_CAST=2,AF285_REC=3,AFP298_META={},afA09GlyphFX=new WeakMap(),afV310ArmorReceipts=new WeakMap(),af310RamLabelOwners=new WeakMap();
const H=360,AF285_DOME_META={cols:4,fw:64,fh:64,ground:.82,domeTop:.2},af285DomeImg=()=>({});
let elapsed,W,units,af285Fx,draws,polys,lo;const window={},noop=()=>{},af285Stat=noop,af222Ok=()=>false,af291Observe=(_u,f)=>f(),af291Effect=noop;
const afp179IsBuried=()=>false,af264Buried=()=>false,af264Hidden=()=>false,af264Targetable=u=>u.hp>0&&!u._afp177CaptiveBy,af285Lite=()=>lo,af327Ring=noop;
const af285Portal=()=>({hp:400,max:400}),af285PortalRepair=()=>false,af330Uid=u=>u.uid,af285LibEmit=noop,burst=noop;
const laneX=x=>W*x,laneY=l=>100+l*65,af320PxFor=()=>40,af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:40}),afp298Img=()=>({naturalWidth:400,naturalHeight:400});
const af285Emit=(k,u,o)=>{const f={id:af285Fx.length,k,card:u.heroType,team:u.team,lane:u.lane,x0:u.x,x1:u.x,t0:elapsed,...o};af285Fx.push(f);return f;};
const af285Dmg=(u,t,n)=>{const r=Math.min(t.absorb||0,n);t.absorb-=r;t.hp-=n-r;return n-r;};
const ctx={save:noop,restore:noop,beginPath:noop,moveTo:noop,lineTo:noop,closePath:noop,fill(){polys++},translate:(...p)=>draws.push(p),scale:noop,drawImage:(...p)=>draws.push(p.slice(1))};
function go(w,d,l,low,mode){
 W=w;elapsed=1;lo=low;af285Fx=[];afM52Reset();
 const team=d===1?'ally':'enemy',opp=team==='ally'?'enemy':'ally';
 const mk=(uid,x,side=team,heroType='body')=>({uid,x,lane:l,team:side,hp:200,maxHp:200,heroType,absorb:0});
 const u=mk(1,.5,team,'afn_kapi_ustasi'),t=mk(2,.5+d*.07),v=mk(3,.5+d*.09),eater=mk(4,.5+d*.1,opp,'afn_gece_yirticisi');eater.atk=50;
 const u2=mk(5,u.x+d*.18,team,'afn_kapi_ustasi');
 units=mode==='paired'?[t,v,u,u2,eater]:[t,v,u,eater];
 const def=AF285_DEFS[u.heroType];af285Begin(u,def,def.plan(u));
 elapsed=u._af285B;af285BeginCast(u,def);const c=u._af285C;
 elapsed=c.hitAt;af285Impact(u,def,c);af285Phase(u,AF285_REC,def.rec);
 if(mode==='paired'){
  af285Begin(u2,def,def.plan(u2));elapsed=u2._af285B;af285BeginCast(u2,def);elapsed=u2._af285C.hitAt;af285Impact(u2,def,u2._af285C);af285Phase(u2,AF285_REC,def.rec);
 }
 const effects=af285Fx.filter(f=>f.k==='sheetfx');
 const paint=(list=effects)=>list.filter(f=>elapsed>=f.t0&&elapsed<f.t0+f.life).map(f=>{draws=[];AF285_VFX.sheetfx(f,(elapsed-f.t0)/f.life);return {id:f.id,x:f.x0,draw:draws.slice()};});
 const dome=(q)=>{draws=[];AF285_CUE.dome(q);return draws.slice();};
 const snap=()=>{polys=0;const rows=afM52Draw(),ward=rows.filter(r=>r[0]==='ward');return {ward,polys,sheet:paint(),domes:[dome(t),dome(v)],shield:[t.absorb,v.absorb],hp:t.hp,x:t.x};};
 const before=snap();
 elapsed+=.04;
 af285Bite(eater,t);if(mode==='replace')af327Shield(t,60,5);
 const captive=t._afp177CaptiveBy===eater,whileHeld=snap(),ownerlessDome=dome({...t});
 const wire=af285NetFx().filter(f=>f.k==='sheetfx'),saved=af285Fx;
 af285ApplyNetFx(JSON.parse(JSON.stringify(wire)));const peer=paint(af285Fx);af285Fx=saved;
 afp177Release(eater);
 elapsed+=.040;const release=snap();
 elapsed=effects[0].t0+effects[0].life+.001;const expiry=snap();
 return {before,whileHeld,release,expiry,wire,peer,ownerlessDome,captive,grants:[c.t?.uid,u2._af285C?.t?.uid??null]};
}
`;
a.equal(route.split(old).length,2);const hosts=[route,route.replace(old,next)].map(s=>{const c=vm.createContext({console});vm.runInContext(pre+s,c);return c;});
let cases=0;const samples=[];
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const lo of [false,true])for(const mode of ['capture','replace','paired']){
 const rs=hosts.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`go(${w},${d},${l},${lo},'${mode}')`,c))));const [r,g]=rs;
 a.equal(r.whileHeld.domes[0].length,1);
 a.equal(g.whileHeld.domes[0].length,mode==='replace'?1:0);
 a.equal(g.whileHeld.domes[1].length,mode==='paired'?1:0);
 a.equal(g.release.domes[0].length,1);a.equal(g.ownerlessDome.length,1);
 const scrub=r=>({...r,whileHeld:{...r.whileHeld,domes:[null,r.whileHeld.domes[1]]}});a.deepEqual(scrub(r),scrub(g));
 a.deepEqual(r.grants,mode==='paired'?[2,3]:[2,null]);a.equal(r.captive,true);
 a.deepEqual(r.before.ward.map(x=>x[1]),mode==='paired'?[2,3]:[2]);a.deepEqual(r.whileHeld.ward.map(x=>x[1]),mode==='paired'?[3]:[]);
 a.deepEqual(r.release.ward.map(x=>x[1]),mode==='paired'?[2,3]:mode==='capture'?[2]:[]);
 a.equal(r.whileHeld.hp,200);a.equal(r.whileHeld.shield[0],mode==='replace'?60:3);
 a.equal(r.before.sheet.length,mode==='paired'?2:1);a(r.whileHeld.sheet.every(x=>x.draw.length===2));a.deepEqual(r.whileHeld.sheet.map(x=>x.x),r.before.sheet.map(x=>x.x));a.equal(r.release.sheet[0].x,r.before.sheet[0].x);if(mode==='capture')a.notEqual(r.release.x,r.before.x);
 a.equal(r.wire.length,r.whileHeld.sheet.length);a.equal(r.peer.length,r.wire.length);a(r.peer.every((p,i)=>Math.abs(p.x-(1-r.wire[i].x0))<1e-8&&p.draw.length===2));
 if(w===740&&d===1&&l===0&&!lo)samples.push({mode,before:r.before,stockHeld:r.whileHeld,candidateHeld:g.whileHeld,release:g.release,mirrorSheetParity:g.peer,ownerlessDome:g.ownerlessDome});cases++;
}
console.log(JSON.stringify({cases,samples,base:'cd46d4cf4f6ab0e7cf5c38a965514d3812b55aab6c1f3fa91d6d45d12e6798f7'},null,2));
