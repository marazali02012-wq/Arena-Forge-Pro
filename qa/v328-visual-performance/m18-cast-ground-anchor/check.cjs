const fs=require('fs'),crypto=require('crypto'),a=require('assert/strict');
const raw=fs.readFileSync(0),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
a.equal(hash(raw),'93470ce581ebbd1d78420dcb3594f9d2d5d5b83040805cab0d59e3d4e97ea115');
const s=raw.toString();
function cut(x,y){const p=s.indexOf(x),q=s.indexOf(y,p+x.length);a(p>=0&&q>p);return s.slice(p,q)}
const lib=cut('AF285_VFX.lib=function','/* ---- Buz şifası');
const def=cut('AF285_DEFS.af37_buz_sovalyesi=','AF285_VFX.frost_ridge=');
const emit=cut('function af285LibEmit','const afM53PostImpactOwners=');
const net=cut('function af285Emit(k,u,o)','/* ---- yetenek akışı');
const old="(f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice');";
a.equal(lib.split(old).length,2);
const added=old.slice(0,-1)+"||(f.card==='af37_buz_sovalyesi'&&name==='fx_ice_slash'&&from===0&&to===2);";
const green=lib.replace(old,added);
const model=new Function('world','units','onFrame','onFx','elapsed','blue',`
const AF285_DEFS={},AF285_VFX={lib:()=>{},frost_ridge:()=>{}},AF285_LIBKEYS=['fx_ice_slash'],AF285_WIND=1,AF285_CAST=2;
let af285Fx=[],af285FxSeq=0;const LOW_POWER_DEVICE=false,af310RamLabelOwners=new WeakMap(),afA09GlyphFX=new WeakMap();
const afM53PostImpactOwners=new WeakMap(),afM43HolyOwners=new WeakMap(),afM22BreakOwners=new WeakMap(),afM46FlaskOwners=new WeakMap();
const af285Dir=u=>blue?1:-1,af285At=(l,x)=>({x:world.x(x),y:world.y(l),px:68}),
af285Pos=u=>u._vis||af285At(u.lane,u.x),af285FxFrame=onFrame;
`+net+emit+def+'return {d:AF285_DEFS.af37_buz_sovalyesi,wire:af285NetFx,apply:af285ApplyNetFx,read:()=>af285Fx};');
const renderer=block=>new Function('world','units','onFrame','elapsed',`
const AF285_VFX={},AF285_LIBKEYS=['fx_ice_slash'],afM53PostImpactOwners=new WeakMap(),afM43HolyOwners=new WeakMap(),afM22BreakOwners=new WeakMap(),afM46FlaskOwners=new WeakMap();
const af285At=(l,x)=>({x:world.x(x),y:world.y(l),px:68}),af285Pos=u=>u._vis||af285At(u.lane,u.x),af285FxFrame=onFrame;
`+block+'return AF285_VFX.lib;');
const r0=renderer(lib),r1=renderer(green),rows=[];
for(const w of [740,800])for(const lane of [0,1,2])for(const dir of [1,-1]){
 const world={x:x=>w*(.08+.84*x),y:l=>110+68*l};
 const src={heroType:'af37_buz_sovalyesi',lane,x:.50,team:dir===1?'ally':'enemy',hp:100};
 const instance=model(world,[],()=>{},()=>{},1,dir===1);
 instance.d.onCast(src);
 const f=instance.read().find(f=>f.k==='lib');a.equal(f.b,2);a(Math.abs(f.x0-(.50+.035*dir))<1e-8);
 const neighbor={team:src.team,lane,x:f.x0+.010*dir,hp:99,_vis:{x:world.x(f.x0+.010*dir)+dir*14,y:world.y(lane)-20,px:91}};
 const packet=JSON.parse(JSON.stringify(instance.wire()));instance.apply(packet);
 const peer=instance.read().find(f=>f.k==='lib');a.equal(peer.x0,1-f.x0);a.equal(peer.card,f.card);a.equal(peer.b,f.b);
 for(const p of [.01,.45,.91]){
  const base=[],bad=[],fixed=[],remote=[],unchanged=[],impact0=[],impact1=[];
  r0(world,[src],(...z)=>base.push(z),1)(f,p);
  r0(world,[src,neighbor],(...z)=>bad.push(z),1)(f,p);
  r1(world,[src,neighbor],(...z)=>fixed.push(z),1)(f,p);
  r1(world,[{...neighbor,x:1-neighbor.x}],(...z)=>remote.push(z),1)(peer,p);
  r1(world,[src],(...z)=>unchanged.push(z),1)(f,p);
  a.deepEqual(fixed,base);a(Math.abs(remote[0][2]-(w-fixed[0][2]))<1e-8);a.deepEqual(remote[0].slice(3,6),fixed[0].slice(3,6));a.notEqual(remote[0][6],fixed[0][6]);a.deepEqual(unchanged,base);
  a.equal(bad[0][3]-base[0][3],-20);
  a.equal(bad[0][1],base[0][1]);a.equal(bad[0][5],base[0][5]);
  const impact={...f,b:311};
  r0(world,[src,neighbor],(...z)=>impact0.push(z),1)(impact,p);
  r1(world,[src,neighbor],(...z)=>impact1.push(z),1)(impact,p);
  a.deepEqual(impact0,impact1);
  rows.push({w,lane,dir,p,number:base[0][1],offset:[bad[0][2]-base[0][2],bad[0][3]-base[0][3]],visualSize:[base[0][4],bad[0][4]]});
 }
}
const start=s.indexOf(lib),loc=start+lib.indexOf(old);
const token=Buffer.from(old),out=Buffer.from(added),bpos=raw.indexOf(Buffer.from(lib))+Buffer.byteLength(lib.slice(0,lib.indexOf(old)));
a(raw.subarray(bpos,bpos+token.length).equals(token));
const candidate=Buffer.concat([raw.subarray(0,bpos),out,raw.subarray(bpos+token.length)]);
a(Buffer.concat([candidate.subarray(0,bpos),token,candidate.subarray(bpos+out.length)]).equals(raw));
console.log(JSON.stringify({base:hash(raw),candidate:hash(candidate),delta:out.length-token.length,rows,edit:{old,new:added},scope:'exact definition casts, emitted FX, serialized/mirrored net path, isolated library rendering; modeled visible neighbors, not native/natural matchmaking'},null,2));
