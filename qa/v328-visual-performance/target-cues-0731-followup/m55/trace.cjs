'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const fixture=`
let elapsed=1,W,draws=[],units=[],logs=[];
const AF285_DEFS={},AF285_VFX={},AF285_CLOCKS=[],AF285_WIND=1,AF285_CAST=2,AF285_REC=3;
const af285Lite=()=>false,af285Stat=()=>{},af291Effect=()=>{},af291Observe=(u,f)=>f(),af222Ok=()=>false;
const af264Targetable=u=>u.hp>0&&!u._afp177CaptiveBy,af264Hidden=()=>false,af264Buried=()=>false;
const af285Emit=(k,u,o)=>{const fx={id:logs.length,k,card:u.heroType,team:u.team,x0:u.x,lane:u.lane,t0:elapsed,...o};logs.push(fx);return fx;};
const laneX=x=>W*x,laneY=l=>120+l*45,af320PxFor=()=>40,af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:40});
const ctx={save(){},restore(){},beginPath(){},moveTo(x,y){draws.push([x,y]);},lineTo(){},closePath(){},fill(){},translate(x,y){draws.push(['position',x,y]);},scale(){},arc(){},stroke(){},rotate(){}};
const af285Dmg=(u,v,n)=>{v.hp-=n;return n;},afM58Hit=()=>{},af330Uid=u=>u.uid,afM58Kind='afn_gece_yirticisi',afM58Hold=()=>{},af285LibEmit=()=>{};
function run(w,d,l,mode){
 W=w;elapsed=1;logs=[];AF285_CLOCKS.length=0;afM55Winds=new WeakMap();afM55Marks=new WeakMap();
 const team=d>0?'ally':'enemy', enemy=d>0?'enemy':'ally';
 const u={uid:7,team,lane:l,x:.50,hp:100,heroType:'afn_kirik_saat_efendisi'};
 const actor=(uid,x,lane,extras={})=>({uid,x,lane,team:enemy,hp:100,maxHp:100,...extras});
 const t=actor(11,u.x+d*.15,l), boss=actor(24,u.x+d*.17,l,{isBoss:true}),wrong=actor(22,u.x+d*.149,(l+1)%3),barrier=actor(32,u.x+d*.19,l,{isBarrier:true}), immune=actor(33,u.x+d*.20,l,{immuneUntil:10});
 const bite={uid:41,x:t.x-d*.04,lane:l,team,hp:200,maxHp:200,atk:50,heroType:afM58Kind};
 units=[wrong,boss,t,barrier,immune,u,bite];
 function fresh(){for(const v of units) v._vis=v._afp177CaptiveBy?null:{x:laneX(v.x),y:laneY(v.lane),px:40};}
 function marks(){fresh();draws=[];const rows=afM55Draw();return {rows,paint:draws.length};}
 const def=AF285_DEFS[u.heroType],plan=def.plan(u);
 af285Begin(u,def,plan);elapsed=u._af285B;af285BeginCast(u,def);const casting=marks(),c=u._af285C;
 if(mode==='pre-exit')t.lane=(l+1)%3;
 if(mode==='pre-death')t.hp=0;
 elapsed=c.hitAt;af285Impact(u,def,c);af285Phase(u,AF285_REC,def.rec);
 const tick=elapsed;af285ClockStep();
 const spawned=logs.find(f=>f.k==='clock_field');
 const receipt=afA10ClockFieldReceipt.has(c);
 const first=marks();
 if(!spawned)return {w,d,l,mode,target:plan.t.uid,casting,first,receipt};
 draws=[];AF285_VFX.clock_field(spawned,.12);const ground=draws.slice();
 if(mode.startsWith('capture')){af285Bite(bite,t);}
 if(mode==='invalid-dead')t.hp=0;
 if(mode==='immune')t.immuneUntil=10;
 if(mode==='leaves')t.lane=(l+1)%3;
 if(mode==='ghost')t._afBattleGhost=true;
 elapsed=tick+.1;af285ClockStep();const affected=marks();
 if(mode==='capture-release')afp177Release(bite);
 elapsed=tick+.15;const post=marks();
 elapsed=tick+.55;const tail=marks();
 elapsed=tick+2.60;af285ClockStep();const expires=AF285_CLOCKS.length;
 return {w,d,l,mode,target:plan.t.uid,casting,first,affected,post,tail,receipt,expires,
  ground0:ground[0],groundPaint:ground.length,
  field:{lane:spawned.lane,x:spawned.x0,life:spawned.life},hp:t.hp,stun:t.stunUntil,slow:t.slowUntil,captive:!!t._afp177CaptiveBy};
}
`;
const cs=process.argv.slice(2).map(p=>{const c=vm.createContext({console});vm.runInContext(fixture+fs.readFileSync(p,'utf8'),c);return c;});
const rows=[];
for(const w of [740,800])for(const l of [0,1,2])for(const d of [-1,1])
 for(const mode of ['valid','pre-exit','pre-death','capture','capture-release','invalid-dead','immune','leaves','ghost']){
 const pair=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${d},${l},'${mode}')`,c))));
 const [a,b]=pair;assert.equal(a.target,11);assert.equal(a.casting.rows[0][0],'wind');assert(Math.sign(a.casting.rows[0][4]-.50*w)===d);
 if(mode.startsWith('pre-')){assert.deepEqual(a,b);assert.equal(a.receipt,false);assert.equal(a.first.paint,0);}
 else{
  assert.deepEqual(a.first,b.first);assert(a.receipt);assert.deepEqual(a.field,{lane:l,x:.50+d*.15,life:2.6});
  assert.deepEqual(a.ground0,['position',w*a.field.x,120+l*45]);assert(a.groundPaint>0);assert.equal(a.expires,0);
  assert.equal(a.first.rows.find(r=>r[1]===11)[0],'stun');assert.equal(a.first.rows.find(r=>r[1]===24)[0],'slow');
  assert(!a.first.rows.some(r=>[22,32,33].includes(r[1])));
  if(mode.startsWith('capture')){
   assert.equal(a.hp,69);assert(a.affected.rows.some(r=>r[1]===11));assert.equal(a.affected.paint-b.affected.paint,16);
   assert(!b.affected.rows.some(r=>r[1]===11));assert(b.affected.rows.some(r=>r[1]===24));
   if(mode==='capture-release')assert.deepEqual(a.post,b.post);
   else assert(!b.post.rows.some(r=>r[1]===11));
   const scrub=x=>Object.fromEntries(Object.entries(x).filter(([k])=>!['affected','post'].includes(k)));
   assert.deepEqual(scrub(a),scrub(b));
  }else assert.deepEqual(a,b);
 }
 rows.push({a,b});
}
console.log(JSON.stringify(rows));
