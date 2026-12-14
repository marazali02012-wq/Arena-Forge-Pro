'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const fixture=`
let W,elapsed=1,H=360,af285Fx=[],units=[],draws=[],damage=[],nextId=1, af291EffectSource=null;
const AF285_DEFS={},AF285_VFX={},AF285_WIND=1,AF285_CAST=2,AF264={assassin:'stealth',earth:'earth'};
let afM59Chips=[],afM58Bites=[],afM58Captive,afM55Winds,afM55Marks,afM54Shots,afM53Lines,afM53Knots,
afM51Glow,afM50Tempo,afM50Slow,afM50Flights,afV310WallOwned,afV310WallSeq,afV310ObeliskIds,afV310ObeliskSeq,af285Scan,afV310MightOwn;
const afV310QuakeQueue=[],afV310FrostWaves=[],afV310Needles=[],afV310WallFx=[],afV310SealShapes=[],afV310ObeliskMarks=[],afV310Fractures=[],
afV310Eagles=[],afV310Horns=[],afV310EchoVfx=[],afM30GroundContacts=[],AF285_LATER=[],AF285_POOLS=[],AF285_SOULS=[],AF285_PULLS=[],AF285_CLOCKS=[];
const afM52Reset=()=>{},afA09GlyphFX=new WeakMap(),afA09GlyphLive=()=>true;
const laneX=x=>W*x,laneY=l=>100+l*50,af320PxFor=()=>40,af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:40});
const af264Type=u=>u.heroType,afp179IsBuried=u=>!!u.buried,af264Fx=()=>{},af285Lite=()=>false,unitAttackRange=()=>.16;
const ctx={globalAlpha:1,save(){},restore(){},beginPath(){},moveTo(...xy){draws.push(['primitive',...xy])},lineTo(){},closePath(){},fill(){},
translate(x,y){draws.push(['translate',x,y]);},scale(x,y){draws.push(['scale',x,y]);},drawImage(...x){draws.push(['atlas',...x.slice(1)]);}};
const af327Zig=(...args)=>draws.push(['zig',...args]);
const af285ChainImg=()=>null, AF285_CHAIN_META={left:.1,right:.9,ground:.8,fw:100,fh:100};
const af285Emit=(k,u,o)=>{const f={id:nextId++,k,team:u.team,card:u.heroType,lane:u.lane,x0:u.x,x1:u.x,t0:elapsed,a:0,b:0,...o};af285Fx.push(f);return f;};
const af285Stat=()=>{},af285LibEmit=()=>null;
const af285Dmg=(u,t,n)=>{const dealt=t.fullAbsorb?0:Math.min(t.hp,n);t.hp-=dealt;damage.push([t.uid,dealt]);return dealt;};
function run(w,d,l,mode){
 W=w;elapsed=1;af285ResetBattleEffects();draws=[];damage=[];nextId=1;
 const team=d===1?'ally':'enemy',enemy=d===1?'enemy':'ally';
 const u={uid:6,team,lane:l,x:.50,hp:125,atk:20,heroType:afM49Kind};
 const t={uid:11,team:enemy,lane:l,x:.50+d*.12,hp:100};
 const second={uid:22,team:enemy,lane:l,x:.50+d*.205,hp:100};
 const third={uid:33,team:enemy,lane:l,x:.50+d*.27,hp:100};
 const cross={uid:44,team:enemy,lane:(l+1)%3,x:.50+d*.14,hp:100};
 if(mode==='root-only'){t.hp=10;second.fullAbsorb=true;}
 units=[third,second,cross,u,t];
 const def=AF285_DEFS[afM49Kind],plan=def.plan(u),c={t:plan.t,x:plan.x,lane:l};
 def.onCast(u,c);elapsed+=.14;def.impact(u,c);
 const f=af285Fx[1],key=afM49FX.get(f),announced=f.x1;
 function draw(f){draws=[];AF285_VFX.chain_hop(f,.5);return draws.slice();}
 const before=draw(f),beforeWire=af285NetFx().find(q=>q.id===f.id),queued=AF285_LATER.length;
 if(mode==='reset'){
  af285ResetBattleEffects();return {w,d,l,mode,plan:plan.t.uid,queued,receiptPruned:afM49RootDraw().length===0,queueAfter:AF285_LATER.length,fxAfter:af285Fx.length,wireAfter:af285NetFx().length};
 }
 if(mode==='moved'||mode==='root-only')second.x+=d*.025;
 if(mode==='hidden')second._af285AirUntil=8;
 if(mode==='dead')second.hp=0;
 if(mode==='removed')units=units.filter(v=>v!==second);
 if(mode==='wrong-lane')second.lane=(l+1)%3;
 if(mode==='replacement')units[units.indexOf(second)]={...second,x:second.x+d*.02};
 elapsed=AF285_LATER[0].t;AF285_LATER.shift().fn();
 const status={confirmed:key.confirmed,uid:key.uid??null,root:key.root,hitX:key.x??null};
 const after=draw(f),afterWire=af285NetFx().find(q=>q.id===f.id);
 const local=after.find(v=>v[0]==='zig')??null;
 const cloneList=JSON.parse(JSON.stringify([afterWire]));
 af285ApplyNetFx(cloneList);
 const mirrored=af285Fx[0],mirror=draw(mirrored).find(v=>v[0]==='zig')??null;
 return {w,d,l,mode,plan:plan.t.uid,announced,before,beforeWire,after,afterWire,status,local,mirror,localX:w*second.x,mirrorX:w*(1-second.x),damage,thirdHP:third.hp,crossHP:cross.hp};
}
`;
const cs=process.argv.slice(2).map(p=>{const c=vm.createContext({console});vm.runInContext(fixture+fs.readFileSync(p,'utf8'),c);return c;});
const rows=[];
const fields=['a','b','card','id','k','lane','life','t0','team','x0','x1'].sort();
for(const w of [740,800])for(const l of [0,1,2])for(const d of [-1,1])for(const mode of ['stationary','moved','root-only','hidden','dead','removed','wrong-lane','replacement','reset']){
 const [old,n]=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${d},${l},'${mode}')`,c))));
 assert.equal(old.plan,11);assert.deepEqual(old.damage,n.damage);
 if(mode==='reset'){
  assert.deepEqual(old,n);assert.equal(n.queued,1);assert(n.receiptPruned);assert.equal(n.queueAfter+n.fxAfter+n.wireAfter,0);
 } else {
  assert.deepEqual(old.before,n.before);assert.deepEqual(old.beforeWire,n.beforeWire);assert.deepEqual(old.after,n.after);assert.deepEqual(old.status,n.status);
  assert.deepEqual(Object.keys(n.afterWire).sort(),fields);
  assert.equal(n.thirdHP,100);assert.equal(n.crossHP,100);
  if(['moved','root-only'].includes(mode)){
   assert.equal(n.status.uid,22);assert(n.status.confirmed);
   if(mode==='root-only'){assert(n.status.root);assert.equal(n.damage[1][1],0);}
   assert.equal(n.afterWire.x1,n.status.hitX);assert.equal(old.afterWire.x1,old.announced);
   assert.equal(n.local[3],n.localX);assert.equal(n.mirror[3],n.mirrorX);
   assert(Math.abs(old.mirror[3]-n.mirror[3])>15);
   const onlyX=f=>Object.fromEntries(Object.entries(f).filter(([k])=>k!=='x1'));
   assert.deepEqual(onlyX(old.afterWire),onlyX(n.afterWire));
  } else {
   assert.deepEqual(old,n);
   if(mode!=='stationary'){
    assert(!n.status.confirmed);assert.equal(n.status.uid,null);assert(n.after.every(v=>v[0]==='zig'));
    assert.equal(n.damage.length,1);assert.equal(n.afterWire.x1,n.announced);
   }
  }
 }
 rows.push({old,n});
}
console.log(JSON.stringify(rows));
