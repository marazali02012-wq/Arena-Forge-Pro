'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const files=process.argv.slice(2,4);a.equal(files.length,2);
const hashes=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','f9304ffda349797e7e4f3d14b6b972f0ec4e399e1de7431eb626af7f4cd6ca05'];
function read(path,hash){
 const b=fs.readFileSync(path);a.equal(sha(b),hash);
 const cut=(x,y)=>{const i=b.indexOf(x),j=b.indexOf(y,i+x.length);a(i>=0&&j>i,x);return b.subarray(i,j).toString('utf8');};
 const row=[
 ['var AF285_DEFS','function af285Def(u)'],
 ['function af285Emit(k,u,o){','/* ---- yetenek akışı'],
 ['function af285Impact(u,def,c){','function af285Cancel(u,def,why)'],
 ['function af285Later(delay,fn)','let af291EffectSource'],
 ['AF285_DEFS.af37_ates_buyucusu={','/* ---------- 3. ATEŞ ELEMENTALİ'],
 ['const AFP298_META =','const AFP298_IMG ='],
 ['const AFP298_IMG =','function afp298Img('],
 ['function afp298Emit(u, c, when) {','/* Lav Golemi:'],
 ['  const I = af285Impact; af285Impact = function (u, def, c) { const was','\n})();']
 ].map(([x,y],i)=>cut(i===4&&hash===hashes[1]?'const afM41RingByCast':x,y));
 const hooks=['af285Fx:af285NetFx()','try{af285ApplyNetFx(snapshot.af285Fx);}catch(_){}'];
 for(const x of hooks){a(b.indexOf(x)>0);a.equal(b.indexOf(x,b.indexOf(x)+1),-1);}
 const applyGuard=cut('  applyOnlineSnapshot:function(snapshot,sequence){','    const clamp=');
 a(applyGuard.includes('!ctx.active||ctx.authority'));
 const serializer=cut('function af285NetFx(){','/* ---- yetenek akışı');
 const dispatcher=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
 return {src:row.join('\n'),serializer,dispatcher,hooks,applyGuard};
}
const R=files.map((p,i)=>read(p,hashes[i]));
for(const k of ['serializer','dispatcher','hooks','applyGuard'])a.deepEqual(R[0][k],R[1][k]);
function context(R,P){
 const {width}=P,marks=[],req=[],image={naturalWidth:256,naturalHeight:256};
 const ctx={globalAlpha:1,save(){},restore(){},translate(...x){marks.push(['translate',...x]);},scale(...x){marks.push(['scale',...x]);},drawImage(im,...q){a.equal(im,image);marks.push(['draw',...q]);},
 beginPath(){},arc(...x){marks.push(['ball',...x]);},fill(){}};
 const E={ctx,units:[],elapsed:1.0,window:{},LOW_POWER_DEVICE:false,AF285_VFX:{},AF285_CUE:{},AF285_LATER:[],af291EffectSource:null,
 afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),af285Fx:[],af285FxSeq:0,
 laneX:x=>x*width,laneY:(l,x)=>140+l*55+x/80,
 af285At:(l,x)=>({x:x*width,y:140+l*55+x*width/80,px:38+l*5}),
 af285Hittable:t=>!!t&&t.hp>0,af285Dmg:(_u,t,amt)=>t.hp-=amt,af285Burn(){},af291Observe:(_u,f)=>f(),af285Stat(){},afp298Img:i=>{req.push(i);return image;},af327Glow(){}};
 const API=vm.runInNewContext(R.src+`\n({D:AF285_DEFS.af37_ates_buyucusu,af285Impact,af285Emit,
 take(){return {${R.hooks[0]}};}, apply(snapshot){${R.hooks[1]}},
 draw(){${R.dispatcher}}, ownerMeta(f){return typeof afM41RingBySheet==='undefined'?undefined:afM41RingBySheet.get(f);}})`,E);
 return {E,API, sample(t){E.elapsed=t;marks.length=0;req.length=0;API.draw();return {marks:marks.map(x=>[...x]),req:[...req]};}};
}
function scenario(T,P){
 const host=context(T,P),guest=context(T,P),{width,lane,team,motion,pressure}=P,other=team==='ally'?'enemy':'ally';
 const u={uid:1,heroType:'af37_ates_buyucusu',team,lane,x:.32,hp:100,atk:60};
 const t={uid:2,heroType:'fixture',team:other,lane,x:.48,hp:100};host.E.units.push(u,t);
 const c={t,x:t.x,lane,data:{},done:false};
 host.API.D.onCast(u,c);
 if(motion==='caster'||motion==='both')u.lane=(lane+1)%3;
 if(motion==='both'||motion==='victim')t.lane=(lane+1)%3;
 if(motion==='both')t.x=.69;
 if(motion==='walk')t.x=.53;
 if(pressure==='full')for(let i=0;i<30;i++)host.API.af285Emit('label',u,{life:.9});
 host.E.elapsed=1.38;host.API.af285Impact(u,host.API.D,c);
 const ring=host.E.af285Fx.find(f=>f.k==='ember_ring'),sheet=host.E.af285Fx.find(f=>f.k==='sheetfx');
 a(ring&&sheet);a.equal(ring.lane,lane);
 const local=host.sample(1.60),ms=JSON.stringify(host.API.take()),packet=JSON.parse(ms);
 a(packet.af285Fx.length<=24);
 const expected=packet.af285Fx.find(f=>f.k==='sheetfx');a(expected);a.equal(expected.lane,sheet.lane);a.equal(expected.x0,sheet.x0);
 a(!('anchor' in expected)&&!('ownerMeta' in expected));
 guest.E.elapsed=1.60;guest.API.apply(packet);
 const mirrored=guest.E.af285Fx.find(f=>f.k==='sheetfx');a(mirrored);
 a.equal(mirrored.team,other);a.equal(mirrored.lane,expected.lane);a.equal(mirrored.x0,1-expected.x0);a.equal(guest.API.ownerMeta(mirrored),undefined);
 const remote=guest.sample(1.60);
 const altered=JSON.parse(ms);altered.af285Fx.find(f=>f.k==='sheetfx').anchor={lane:ring.lane,x:ring.x0};guest.API.apply(altered);
 a.notEqual(guest.E.af285Fx.find(f=>f.k==='sheetfx'),mirrored);a.deepEqual(guest.sample(1.60),remote);
 guest.API.apply(packet);a.deepEqual(guest.sample(1.60),remote);
 a.equal(local.marks.filter(q=>q[0]==='draw').length,1);a.equal(remote.marks.filter(q=>q[0]==='draw').length,1);
 a.equal(remote.marks.find(q=>q[0]==='translate')[1],(1-expected.x0)*width);
 a.equal(guest.sample(2.38001).marks.length,0);
 if(T===R[1]){
  const r=host.API.ownerMeta(sheet);a.deepEqual([r.lane,r.x],[ring.lane,ring.x0]);
  a.equal(local.marks.find(q=>q[0]==='translate')[1],ring.x0*width);
 }
 return {local,remote,ms,wire:[expected.lane,expected.x0],truth:[ring.lane,ring.x0],hp:t.hp};
}
let cases=0,remoteExact=0,localFixed=0,inherited=0;
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const motion of ['still','caster','victim','both','walk'])for(const pressure of ['normal','full']){
 const options={team,lane,width,motion,pressure};const x=scenario(R[0],options),y=scenario(R[1],options);
 a.equal(x.ms,y.ms);a.deepEqual(x.remote,y.remote);a.equal(x.hp,y.hp);remoteExact++;
 if(JSON.stringify(x.local)!==JSON.stringify(y.local)){a(['caster','both'].includes(motion));localFixed++;}
 if(x.wire[0]!==x.truth[0]||x.wire[1]!==x.truth[1])inherited++;
 cases++;
}
a.equal(localFixed,48);a.equal(inherited,48);
console.log(JSON.stringify({cases,remoteExact,localFixed,inheritedWrongAnchor:inherited,base:hashes[0],master:hashes[1],sharedSerialization:sha(R[0].serializer),
scope:'Exact M41 impact/sheet emitter and real FX transport hooks only, mocked isolated authority and non-authority guest VM. No end-to-end spectator/peer, network request, browser, native/raster or protocol changes.'},null,2));
