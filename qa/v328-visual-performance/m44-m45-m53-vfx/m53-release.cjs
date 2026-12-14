const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),crypto=require('crypto'),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(0),base=sha(raw);a(['aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd','c36edf5c424f5d725bbbb9d0b0cd70abd5ac82e54243b3a0507c724a950ec890','9ece550909d808eb384f1a69159a5e9f3a4762a40163720a0f38e4257f88bab8'].includes(base));
function cut(s,e){const i=raw.indexOf(s),j=raw.indexOf(e,i+s.length);a(i>=0&&j>i,s);return raw.subarray(i,j+e.length).toString();}
function fun(n){const s='function '+n+'(';let i=raw.indexOf(s),e=raw.indexOf('\n',i),line=raw.subarray(i,e).toString();return line.split('{').length===line.split('}').length?line:cut(s,'\n}');}
const old='if(m53Owner&&(!units.includes(m53Owner.target)||m53Owner.target.hp<=0||m53Owner.target.lane!==f.lane||m53Owner.target._af264RootUntil!==m53Owner.until||m53Owner.until<=elapsed))return;';
const neo=old.replace('m53Owner.target.hp<=0||','m53Owner.target.hp<=0||m53Owner.target._afp177CaptiveBy||');
const marker=raw.indexOf(old);a(marker>=0&&raw.indexOf(old,marker+1)<0&&raw.indexOf(neo)<0);
const patch=()=>crypto.createHash('sha256').update(raw.subarray(0,marker)).update(neo).update(raw.subarray(marker+old.length)).digest('hex');
const restore=()=>crypto.createHash('sha256').update(raw.subarray(0,marker)).update(old).update(raw.subarray(marker+old.length)).digest('hex');a.equal(restore(),base);
const source=[
 ...'af285Dir af285At af285Pos laneY laneX af285Foes af285Front af285Hittable af285ValidTarget afp179IsBuried af264Targetable af264Root afM53Ribbon afM53Begin afM53Flight afM53Knot afM53Draw af285LibEmit af285Pushable af285Bite afp177Release afp177Step'.split(' ').map(fun),
 cut('AF285_DEFS.afn_kiragi_dokuyucusu=','\n};'),cut('const M53_PULL=',';'),cut('let afM53Lines=',';'),
 cut('const afM53PostImpactOwners=',';'),cut('AF285_VFX.lib=function(f,p){','\n};')].join('\n');
const fixture=`
let elapsed=1,W=740,H=360,units=[],shows=[],fx=[],af310DragonLayout=null;
const AF_LANE_CENTERS=[.315,.5,.685],AF285_DEFS={},AF285_VFX={},AF285_LIBKEYS=['fx_storm_bind'],afM58Kind='afn_gece_yirticisi',
 afA02VineVictims=new WeakMap(),afM43HolyOwners=new WeakMap(),afM14CounterOwners=new WeakMap(),afM46FlaskOwners=new WeakMap(),afM22BreakOwners=new WeakMap(),
 af320PxFor=()=>40,af264Hidden=()=>false,af264Buried=()=>false,af264Ready=()=>true,af285Lite=()=>false,af264Fx=()=>{},af285Bolt=()=>{},af330Uid=u=>u.uid,
 afM58Hit=()=>{},afM58Hold=()=>{},burst=()=>{};
function af285Dmg(u,t,n){t.hp-=n;return n;}
const af285Emit=(k,u,o)=>{const f={k,card:u.heroType,team:u.team,lane:u.lane,x0:u.x,t0:elapsed,...o};fx.push(f);return f;};
const af285FxFrame=(...p)=>shows.push(p);
function actualFx(z){
 const p=(elapsed-z.t0)/z.life;
 if(!(p>=0&&p<=1))return;
 const fn=AF285_VFX[z.k];if(fn)fn(z,p);
}
const ctx={save(){},restore(){},beginPath(){},moveTo(){},lineTo(){},closePath(){},fill(){}};
function run(w,d,l,kind){
 W=w;elapsed=1;fx=[];
 const team=d===1?'ally':'enemy',opp=team==='ally'?'enemy':'ally';
 const u={uid:7,team,lane:l,x:.5,hp:100,heroType:'afn_kiragi_dokuyucusu'};
 const t={uid:11,team:opp,lane:l,x:.5+d*.16,hp:120,maxHp:120};
 const captor={uid:20,team,lane:l,x:t.x-d*.05,hp:130,maxHp:130,atk:45,heroType:afM58Kind};
 const decoy={uid:23,team:opp,lane:l,x:t.x,hp:110,maxHp:110};
 units=[u,captor,t,decoy];
 const def=AF285_DEFS[u.heroType],p=def.plan(u),cast={t:p.t,x:p.t.x,lane:l,data:{}};
 if(p.t!==t)throw Error('target ordering');
 def.onCast(u,cast);elapsed=1.34;def.impact(u,cast);const z=fx.find(x=>x.k==='lib');const end=t._af264RootUntil;
 function snap(cloned=false){shows=[];const f=cloned?{...z}:z;const knot=afM53Draw().filter(r=>r[0]==='knot');actualFx(f);return {shows:shows.slice(),knot,hp:t.hp,end:t._af264RootUntil,validCapture:t._afp177CaptiveBy===captor,pos:t.x,captiveUntil:t._afp177CaptiveUntil||0,immune:t._afp177ImmuneUntil||0,held:captor._afp177Held===t};}
 elapsed=1.4;const before=snap();
 if(kind!=='control')af285Bite(captor,t);
 const after=snap(),ownerlessAfter=snap(true);
 if(kind==='early-captor-death') {elapsed=1.5;captor.hp=0;}
 if(kind==='early-captor-removed') {elapsed=1.5;units=units.filter(v=>v!==captor);}
 if(kind==='natural-end') elapsed=t._afp177CaptiveUntil+.001;
 if(kind==='expired-packet-early-release') {elapsed=z.t0+z.life+.001;captor.hp=0;}
 afp177Step(0);
 const late=snap(),ownerlessLate=snap(true);
 return {w,d,l,kind,before,after,late,ownerlessAfter,ownerlessLate,end,packet:z};
}
`;
const contexts=[source,source.replace(old,neo)].map(s=>{const c=vm.createContext({});vm.runInContext(fixture+s,c);return c;});
const rows=[];
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const kind of ['control','capture','early-captor-death','early-captor-removed','natural-end','expired-packet-early-release']){
 const [x,y]=contexts.map(c=>JSON.parse(vm.runInContext(`JSON.stringify(run(${w},${d},${l},'${kind}'))`,c)));
 a.deepEqual(x.before,y.before);a.equal(x.before.shows.length,1);a.equal(x.before.knot.length,1);a.deepEqual(x.packet,y.packet);
 if(kind==='control'){a.deepEqual(x.after,y.after);a.deepEqual(x.late,y.late);}
 else {a(x.after.validCapture);a.equal(x.after.end,x.end);a.equal(x.after.knot.length,0);a.equal(x.after.shows.length,1);a.equal(y.after.shows.length,0);}
 const early=kind.startsWith('early-'), ends=early||kind==='natural-end'||kind==='expired-packet-early-release';
 if(ends){a(!y.late.validCapture);a.deepEqual(x.late,y.late);a.equal(y.late.shows.length,early?1:0);a.equal(y.late.knot.length,kind==='natural-end'?0:1);}
 for(const state of ['before','after','late']){
   const physics=z=>Object.fromEntries(Object.entries(z).filter(([k])=>k!=='shows'));
   a.deepEqual(physics(x[state]),physics(y[state]));
 }
 a.deepEqual(x.ownerlessAfter,y.ownerlessAfter);a.deepEqual(x.ownerlessLate,y.ownerlessLate);
 rows.push({w,d,l,kind,captureDraw:y.after.shows.length,lateOwned:y.late.shows.length,lateOwnerless:y.ownerlessLate.shows.length,lateKnot:y.late.knot.length,rootUntil:y.late.end,remainingHp:y.late.hp});
}
console.log(JSON.stringify({base,extract:sha(source),candidate:patch(),offset:marker,rows,scope:'actual source captive release tick and active packet lifetime; synthetic clock and Canvas.'}));
