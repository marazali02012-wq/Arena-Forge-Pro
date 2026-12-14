const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(0),hash=crypto.createHash('sha256').update(raw).digest('hex');
a.equal(hash,'6d87242cb84785a2dcd277aa93b8cd9b408fd83f17e8683cce5a7432ff80648d');
const info=require('../v328-next-m18/result.json');const s=raw.toString();
const cut=(x,y)=>{const p=s.indexOf(x),q=s.indexOf(y,p+x.length);a(p>=0&&q>p);return s.slice(p,q);};
const lib=cut('AF285_VFX.lib=function','/* ---- Buz şifası');a.equal(lib.split(info.edit.new).length,2);
const stock=lib.replace(info.edit.new,info.edit.old);
const make=block=>new Function('world','units','onFrame','maps','elapsed',`
const AF285_VFX={},AF285_LIBKEYS=['fx_ice_slash'],[afM53PostImpactOwners,afM43HolyOwners,afM22BreakOwners,afM46FlaskOwners,afM14CounterOwners]=maps;
const af285At=(l,x)=>({x:world.x(x),y:world.y(l),px:68}),af285Pos=u=>u._vis||af285At(u.lane,u.x),af285FxFrame=onFrame;
const af264Hidden=()=>false,af264Buried=()=>false;
`+block+'return AF285_VFX.lib;');
const a0=make(stock),a1=make(lib);
const emits=[['m18-impact','af37_buz_sovalyesi',311],['m14-counter','af37_samuray',309],['m22-break','afn_ayaz_kalkanlisi',311],['m18-cast','af37_buz_sovalyesi',2]];
let controls=0,fixed=0;const kinds={};
for(const [kind,id,b] of emits)for(const w of [740,800])for(const lane of [0,1,2])for(const side of [1,-1])for(const p of [.03,.45,.97])for(const busy of [false,true]){
 const world={x:x=>w*(.08+.84*x),y:l=>110+68*l},x=.50+side*.02;
 const f={k:'lib',key:'fx_ice_slash',a:0,b,t0:.1,life:1,card:id,x0:x,lane,dir:side,team:side>0?'ally':'enemy'};const out=[[],[]];const units=busy?[{x:x+.008*side,lane,hp:50,team:f.team,_vis:{x:world.x(x)+side*14,y:world.y(lane)-20,px:91}}]:[];
 for(const [i,fn] of [a0,a1].entries()){const maps=Array.from({length:5},()=>new WeakMap()); fn(world,units,(...q)=>out[i].push(q),maps,1)(f,p);}
 a(out[0].length>0&&out[1].length>0);kinds[kind]=(kinds[kind]??0)+1;
 if(kind==='m18-cast'&&busy){a.notDeepEqual(out[0],out[1]);fixed++;}else{a.deepEqual(out[0],out[1],[kind,w,lane,side,p,busy].join('/'));controls++;}
}
console.log(JSON.stringify({hash,controls,fixed,kinds,scope:'existing shared ice atlas renderer, controlled neighboring units, no natural match or Android'},null,2));
