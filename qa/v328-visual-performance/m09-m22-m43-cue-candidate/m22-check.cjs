const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),crypto=require('crypto'),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(0),base=sha(raw);a.equal(base,'9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6');
function cut(s,e){const i=raw.indexOf(s),j=raw.indexOf(e,i+s.length);a(i>=0&&j>i,s);return raw.subarray(i,j+e.length).toString();}
function fun(n){const s='function '+n+'(';let i=raw.indexOf(s),e=raw.indexOf('\n',i),line=raw.subarray(i,e).toString();return line.split('{').length===line.split('}').length?line:cut(s,'\n}');}

const old='  const im=af285DomeImg(u._af285DomeC|0);if(!im)return;';
const neo="  if(u.heroType==='afn_ayaz_kalkanlisi'&&(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed))return;\n"+old;
const i=raw.indexOf(old);a(i>=0&&i===raw.lastIndexOf(old));const out=Buffer.concat([raw.subarray(0,i),Buffer.from(neo),raw.subarray(i+old.length)]);a.equal(sha(Buffer.concat([out.subarray(0,i),Buffer.from(old),out.subarray(i+neo.length)])),base);
const src=[
 ...'af285Dir af285At af285Pos laneY laneX af285Foes af285Front af285Hittable af285ValidTarget afp179IsBuried af264Targetable af285Pushable af285Bite afp177Release afp177Step af285BoneWall af327Shield af285Emit af285LibEmit'.split(' ').map(fun),
 cut('const afM22BreakOwners','\n};'),cut('AF285_CUE.dome=function(u){','\n};'),cut('var AF285_DOME_META=',';')
].join('\n');
const fixture=`
let elapsed=1,W=740,H=360,units=[],af285Fx=[],af285FxSeq=0,draws=[],effects=[],af310DragonLayout=null;
const afM58Kind='afn_gece_yirticisi',AF285_LIBKEYS=["fx_shadow_strike"],LOW_POWER_DEVICE=false,AF_LANE_CENTERS=[.315,.5,.685],AF285_DEFS={},AF285_CUE={},afV310ArmorReceipts=new WeakMap();
const af320PxFor=()=>50,af264Hidden=()=>false,af264Buried=()=>false,af285DomeImg=()=>({}),af285Effect=(...p)=>effects.push(p.slice(1)),af285Lite=()=>false,afM58Hit=()=>{},afM58Hold=()=>{},burst=()=>{},af330Uid=u=>u.uid;
function af285Dmg(u,t,n){const now=Math.min(t.absorb||0,n);t.absorb-=now;t.hp-=n-now;return n-now;}
const ctx={globalAlpha:1,drawImage(...x){draws.push(x.slice(1));}};
function run(w,d,l,kind){
 W=w;elapsed=1;effects=[];
 const team=d===1?'ally':'enemy',opp=team==='ally'?'enemy':'ally';
 const u={uid:11,team,lane:l,x:.5+d*.16,hp:166,maxHp:166,heroType:'afn_ayaz_kalkanlisi'};
 const captor={uid:20,team:opp,lane:l,x:u.x+d*.05,hp:130,maxHp:130,atk:10,heroType:'afn_gece_yirticisi'};
 units=[u,captor];
 const def=AF285_DEFS[u.heroType],p=def.plan(u);if(!p)throw Error('no valid shield target');
 def.impact(u);u._vis={x:laneX(u.x)+8,y:185,px:50};elapsed=1.1;
 function snap(){draws=[];AF285_CUE.dome(u);return {draws:draws.slice(),a:u.absorb,until:u.absorbUntil,hp:u.hp,held:captor._afp177Held===u,cap:u._afp177CaptiveBy===captor,dome:u._af285Dome,break:u._af285DomeB,vis:u._vis};}
 const before=snap();
 if(kind==='expiry')elapsed=4.10;if(kind!=='control')af285Bite(captor,u);
 const after=snap();
 if(kind==='release'){elapsed=1.2;captor.hp=0;afp177Step(0);u._vis={x:laneX(u.x),y:180,px:52};}
 if(kind==='expiry'){elapsed=4.205;afp177Step(0);}
 const final=snap();
 elapsed+=.43;
 const late=snap();
 return {w,d,l,kind,before,after,final,late,effects};
}
`;
const contexts=[src,src.replace(old,neo)].map(s=>{const c=vm.createContext({});vm.runInContext(fixture+s,c);return c;}); const rows=[];
const clean=o=>JSON.stringify(o,(k,v)=>k==='draws'?undefined:v);
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const kind of ['control','held','release','expiry']){
 const [x,y]=contexts.map(c=>JSON.parse(vm.runInContext(`JSON.stringify(run(${w},${d},${l},'${kind}'))`,c)));
 a.equal(clean(x),clean(y));a.deepEqual(x.before,y.before);a.equal(x.before.draws.length,1);
 a.equal(x.after.draws.length,1);a.equal(y.after.draws.length,kind==='control'?1:0);
 if(kind!=='control'){a(x.after.cap);a(!x.after.vis);a(x.after.a>0);a.equal(x.after.hp,166);}
 if(kind==='release'){a(!y.final.cap);a.equal(y.final.draws.length,1);a.deepEqual(x.final,y.final);}
 if(kind==='expiry'){a.equal(y.final.draws.length,0);a.equal(y.late.dome,0);a.equal(y.late.draws.length,0);}
 rows.push({w,d,l,kind,red:x.after.draws.length,green:y.after.draws.length,final:y.final.draws.length,late:y.late.draws.length});
}
console.log(JSON.stringify({base,sha:sha(out),delta:neo.length-old.length,old,new:neo,cases:rows.length,rows},null,2));
