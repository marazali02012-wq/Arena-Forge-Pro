'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const file=process.argv[2],raw=fs.readFileSync(file),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8');
const original="if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring)afM41RingBySheet.set(f,ring);}";
const update="if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring){f.lane=ring.lane;f.x0=ring.x;afM41RingBySheet.set(f,ring);}}";
const offset=raw.indexOf(original);a(offset>=0);a.equal(raw.indexOf(original,offset+1),-1);
const digest=crypto.createHash('sha256');digest.update(raw.subarray(0,offset));digest.update(update);digest.update(raw.subarray(offset+Buffer.byteLength(original)));
const candidateSha=digest.digest('hex');
function cut(x,y){const i=raw.indexOf(x),j=raw.indexOf(y,i+x.length);a(i>=0&&j>i,x);return raw.subarray(i,j).toString('utf8');}
const fragments=[
 ['var AF285_DEFS','function af285Def(u)'],
 ['function af285Emit(k,u,o){','/* ---- yetenek akışı'],
 ['function af285Impact(u,def,c){','function af285Cancel(u,def,why)'],
 ['function af285Later(delay,fn)','let af291EffectSource'],
 ['const afM41RingByCast','/* ---------- 3. ATEŞ ELEMENTALİ'],
 ['const AFP298_META =','function afp298Img('],
 ['function afp298Emit(u, c, when) {','/* Lav Golemi:'],
 ['  const I = af285Impact; af285Impact = function (u, def, c) { const was','\n})();']
].map(([x,y])=>cut(x,y));
const source=fragments.join('\n');
a.equal(source.split(original).length,2);
const candidate=source.replace(original,()=>update);
a.equal(candidate.replace(update,()=>original),source);
const dispatcher=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
const later=cut('  for(let i=0;i<AF285_LATER.length;){','  const scan=');
const hooks=['af285Fx:af285NetFx()','try{af285ApplyNetFx(snapshot.af285Fx);}catch(_){}'];
for(const x of hooks){a(raw.indexOf(x)>0);a.equal(raw.indexOf(x,raw.indexOf(x)+1),-1);}
const wireCode=cut('function af285NetFx(){','/* ---- yetenek akışı');
a.equal(cut('  applyOnlineSnapshot:function(snapshot,sequence){','    const clamp=').includes('!ctx.active||ctx.authority'),true);
function context(S,width){
 const marks=[],requests=[],hits=[],burns=[],sheets=new Map([4,31,34].map(i=>[i,{i,naturalWidth:256,naturalHeight:256}]));
 let recent=[];
 const ctx={globalAlpha:1,save(){recent=[];},restore(){},translate(...x){recent.push(['translate',...x]);},scale(...x){recent.push(['scale',...x]);},
 drawImage(im,...q){marks.push([im.i,recent.map(x=>x.slice()),q]);},
 beginPath(){},arc(){},fill(){}};
 const E={ctx,units:[],elapsed:1.0,window:{},LOW_POWER_DEVICE:false,AF285_VFX:{},AF285_CUE:{},AF285_LATER:[],af291EffectSource:null,
 afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),afM56TempoReceipt:new WeakSet(),af285Fx:[],af285FxSeq:0,
 laneX:x=>x*width,laneY:(l,x)=>140+l*55+x/80,
 af285At:(l,x)=>({x:x*width,y:140+l*55+x*width/80,px:38+l*5}),
 af285Hittable:t=>!!t&&t.hp>0,af285Dmg:(u,t,amt)=>{hits.push([u.uid,t.uid,t.lane,amt,E.elapsed]);return t.hp-=amt;},af285Burn:(u,t,dps,dur)=>burns.push([u.uid,t.uid,dps,dur]),af291Observe:(_u,f)=>f(),af285Stat(){},af327Glow(){},
 afp179IsBuried:()=>false,af264Buried:()=>false,af264Hidden:()=>false,
 afp298Img:i=>{requests.push(i);return sheets.get(i)||null;}};
 const API=vm.runInNewContext(S+`\nAF285_DEFS.afn_mantar_davulcusu={};AF285_DEFS.afn_sedef_pervane={};
 ({advance(){${later}},D:AF285_DEFS.af37_ates_buyucusu,af285Impact,af285Emit,afp298Emit,meta:AFP298_META,
 take(){return {${hooks[0]}};}, apply(snapshot){${hooks[1]}},
 draw(){${dispatcher}}})`,E);
 return {E,API,hits,burns, sample(t){E.elapsed=t;marks.length=0;requests.length=0;API.draw();return {marks:marks.map(x=>[...x]),requests:[...requests]};}};
}
function receipt(row,lane,x,width,meta){
 a(row);a.equal(row[0],4);a.equal(row[1][0][0],'translate');a.equal(row[1][0][1],x*width);
 const px=38+lane*5,w=2*px,y=140+lane*55+x*width/80;
 a(Math.abs(row[2][5]-(y+px*.06-meta[4].bot*w))<1e-8);
 a.equal(row[2][6],w);a.equal(row[2][7],w);
}
function scenario(S,P){
 const {width,lane,team,motion,pressure}=P,other=team==='ally'?'enemy':'ally';
 const host=context(S,width),guest=context(S,width);
 const u={uid:1,heroType:'af37_ates_buyucusu',team,lane,x:.32,hp:100,atk:60}, t={uid:2,heroType:'fixture',team:other,lane,x:.48,hp:100};
 const tempo={uid:3,heroType:'afn_mantar_davulcusu',team,lane:(lane+1)%3,x:.64,hp:100};
 const body={uid:4,heroType:'afn_sedef_pervane',team,lane,x:.72,hp:100};
 host.E.units.push(u,t,tempo,body);
 const c={t,x:t.x,lane,data:{},done:false};
 host.API.D.onCast(u,c);
 if(motion==='caster'||motion==='both')u.lane=(lane+1)%3;
 if(motion==='both'||motion==='victim')t.lane=(lane+1)%3;
 if(motion==='both')t.x=.69;
 if(motion==='walk')t.x=.53;
 if(pressure==='pre')for(let i=0;i<30;i++)host.API.af285Emit('label',u,{life:.9});
 host.E.elapsed=1.38;host.API.af285Impact(u,host.API.D,c);
 host.E.elapsed=1.40;
 const castTempo={lane,x:.30,data:{launchX:.30}};
 host.E.afM56TempoReceipt.add(castTempo);host.API.afp298Emit(tempo,castTempo,'impact');
 host.API.afp298Emit(body,{lane,x:body.x,data:{}},'cast');
 if(pressure==='after')for(let i=0;i<25;i++)host.API.af285Emit('label',u,{life:.9});
 const ring=host.E.af285Fx.find(f=>f.k==='ember_ring'),sheet=host.E.af285Fx.find(f=>f.k==='sheetfx'&&f.a===4);
 a(ring&&sheet);a.equal(ring.lane,lane);
 const local=host.sample(1.60),snapshot=JSON.parse(JSON.stringify(host.API.take()));
 a(snapshot.af285Fx.length<=24);
 const packet=snapshot.af285Fx.find(f=>f.k==='sheetfx'&&f.a===4);
 a.equal(!!packet,pressure!=='after');
 if(packet){a.equal(packet.lane,sheet.lane);a.equal(packet.x0,sheet.x0);}
 guest.E.elapsed=1.60;guest.API.apply(snapshot);
 const remote=guest.sample(1.60);
 guest.API.apply(snapshot);a.deepEqual(guest.sample(1.60),remote);
 if(!packet)a.equal(remote.marks.length,0);
 host.E.elapsed=2.04001;host.API.advance();
 a.equal(guest.sample(2.70).marks.length,0);a.equal(host.sample(2.70).marks.length,0);
 receipt(local.marks.find(x=>x[0]===4),ring.lane,ring.x0,width,host.API.meta);
 if(packet&&S===candidate)receipt(remote.marks.find(x=>x[0]===4),ring.lane,1-ring.x0,width,guest.API.meta);
 return {local,remote,snapshot,ring:[ring.lane,ring.x0],packet,hp:t.hp,hits:host.hits,burns:host.burns,events:JSON.parse(JSON.stringify(host.E.af285Fx))};
}
const noReceipt=[];
for(const W of [source,candidate]){
 const test=context(W,740),u={heroType:'af37_ates_buyucusu',team:'ally',lane:2,x:.65,hp:100};
 test.E.units.push(u);test.API.afp298Emit(u,{lane:0,x:.28,data:{}},'impact');
 noReceipt.push([test.API.take(),test.sample(1.20)]);
}
a.equal(JSON.stringify(noReceipt[0]),JSON.stringify(noReceipt[1]));
let cases=0,wireChangedOnly=0,remoteFixed=0,remoteIdentical=0,pressureDrops=0,bytesChanges=[];
const exclude=x=>x.marks.filter(m=>m[0]!==4);
const fields=['a','b','card','id','k','lane','life','t0','team','x0','x1'];
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const motion of ['still','caster','victim','both','walk'])for(const pressure of ['none','pre','after']){
 const o={team,lane,width,motion,pressure},before=scenario(source,o),after=scenario(candidate,o);
 a.deepEqual(before.local,after.local);a.equal(before.hp,after.hp);a.deepEqual(before.hits,after.hits);a.deepEqual(before.burns,after.burns);
 a.deepEqual(exclude(before.remote),exclude(after.remote));a.deepEqual(before.remote.requests,after.remote.requests);
 a.equal(before.snapshot.af285Fx.length,after.snapshot.af285Fx.length);
 a.equal(before.events.length,after.events.length);
 const strip=(r)=>{const {lane,x0,...rest}=r;return rest;};
 const affected=f=>f.card==='af37_ates_buyucusu'&&f.k==='sheetfx'&&f.a===4;
 for(const k of ['events']){
  for(let i=0;i<before[k].length;i++){
   const x=before[k][i],y=after[k][i];
   if(affected(x)){a.deepEqual(strip(x),strip(y));a.deepEqual([y.lane,y.x0],after.ring);}
   else a.deepEqual(x,y);
  }
 }
 for(let i=0;i<before.snapshot.af285Fx.length;i++){
  const x=before.snapshot.af285Fx[i],y=after.snapshot.af285Fx[i];
  if(affected(x)){
   a.deepEqual(Object.keys(x).sort(),fields);a.deepEqual(Object.keys(x),Object.keys(y));a.deepEqual(strip(x),strip(y));
   const change=Object.keys(x).filter(k=>x[k]!==y[k]);
   a(change.every(k=>k==='lane'||k==='x0'));
   if(change.length){wireChangedOnly++;bytesChanges.push(change.join('+'));}
  }else a.deepEqual(x,y);
 }
 if(!before.packet)pressureDrops++;
 if(JSON.stringify(before.remote)!==JSON.stringify(after.remote)){a(before.packet);a(['caster','both'].includes(motion));remoteFixed++;}
 else remoteIdentical++;
 cases++;
}
a.equal(remoteFixed,48);a.equal(wireChangedOnly,48);a.equal(pressureDrops,60);a.equal(remoteIdentical,132);
console.log(JSON.stringify({cases,wireChangedOnly,remoteFixed,remoteIdentical,pressureDrops,changedFieldSet:[...new Set(bytesChanges)],master:sha(raw),candidateSha,bytes:raw.length+Buffer.byteLength(update)-Buffer.byteLength(original),patchOffset:offset,sourceReversalExact:true,wireCode:sha(wireCode),
scope:'Exact master M41/AFP298 source emitter, verified exact FX serializer/reader unchanged, private wired source replay only. No candidate file written, network/server/protocol changes or native/visual validation.'},null,2));
