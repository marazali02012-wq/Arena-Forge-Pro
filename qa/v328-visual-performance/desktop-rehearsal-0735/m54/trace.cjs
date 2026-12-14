'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const harness=`
const AF285_DEFS={},AF285_VFX={},AF285_WIND=1,AF285_CAST=2,AF285_REC=3,AFP298_META={},AF285_PULLS=[],window={};
let units=[],elapsed=1,fx=[],W,draws=[],paints=0,af285Fx=[],readyFlag=true;
const geometry={afn_kirik_kuklaci:{idle:[[0,100]],height:100}};
const afA09Preload=()=>{},afA09Image={},ready=()=>readyFlag,afp298Img=()=>({naturalWidth:400,naturalHeight:400});
const af285Def=u=>AF285_DEFS[u.heroType],af285Stat=()=>{},af291Observe=(u,f)=>f(),af222Ok=()=>false,af285Lite=()=>false,afp179IsBuried=()=>false,af264Buried=()=>false,af264Hidden=()=>false,
 af264Targetable=u=>u.hp>0&&!u._afp177CaptiveBy,af330Uid=u=>u.uid,unitAttackRange=()=>.065,af291Effect=()=>{};
const laneX=x=>W*x,laneY=l=>120+l*45,af320PxFor=()=>40,af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:40});
const ctx={globalAlpha:1,save(){},restore(){},beginPath(){},moveTo(x,y){draws.push([x,y]);},lineTo(){},closePath(){},fill(){},translate(x,y){draws.push(['position',x,y]);},scale(x,y){draws.push(['scale',x,y]);},stroke(){},bezierCurveTo(){},drawImage(...args){paints++;draws.push(['drawImage',...args.slice(1)]);}};
const af285Emit=(k,u,o)=>{const f={id:af285Fx.length,k,card:u.heroType,team:u.team,lane:u.lane,x0:u.x,x1:u.x,t0:elapsed,...o};af285Fx.push(f);return f;};
const af285Effect=(u,k,x,life,a,b)=>af285Emit(k,u,{x0:x,life,a,b});
const af267DelayAttack=(v,s)=>{v.delayed=elapsed+s;};
const af285Dmg=(u,v,n)=>{v.hp-=n;return n;},afM58Hit=()=>{},afM58Kind='afn_gece_yirticisi',afM58Hold=()=>{},af285LibEmit=()=>{};
window.__AF285Pose=u=>af285PoseOf(u);
function run(w,d,l,mode){
 W=w;elapsed=1;draws=[];af285Fx=[];AF285_PULLS.length=0;readyFlag=true;
 const team=d===1?'ally':'enemy', enemy=d===1?'enemy':'ally';
 const u={uid:7,lane:l,team,hp:120,x:.5,heroType:afM54Kind};
 const actor=(uid,x,lane)=>({uid,x,lane,team:enemy,hp:100,maxHp:100});
 const t=actor(11,.5+d*.16,l), other=actor(22,.5+d*.168,l),wrong=actor(33,.5+d*.1,(l+1)%3),near=actor(24,.5+d*.05,l);
 units=[wrong,near,other,t,u];
 const def=AF285_DEFS[afM54Kind],p=def.plan(u);af285Begin(u,def,p);
 const body=()=>{const v=afA09Draw(u,ctx,{hurtAt:-Infinity},elapsed,laneX(u.x),laneY(u.lane),40,d,1,false,false,.3);u._vis=v?{...v,x:laneX(u.x),y:laneY(u.lane),px:40}:null;return v;};
 const flight=()=>{draws=[];const rows=afM54Fly();return {rows,draws:draws.length,first:draws[0]??null,socket:u._afA09Socket??null};};
 const glyph=f=>{draws=[];paints=0;AF285_VFX.sheetfx(f,.25);return {paints,draws:draws.slice()};};
 const pre=body();elapsed=u._af285B;af285BeginCast(u,def);const c=u._af285C;
 elapsed+=.15;const castBody=body(), cast=flight();
 if(mode==='not-ready'){readyFlag=false;body();}
 if(mode==='missing-tick')u._afA09Socket={...u._afA09Socket,t:elapsed-.001};
 const fallback=flight();readyFlag=true;
 if(mode==='pre-dead')t.hp=0;
 if(mode==='pre-exit')t.lane=(l+1)%3;
 elapsed=c.hitAt;af285Impact(u,def,c);af285Phase(u,AF285_REC,def.rec);
 const f=af285Fx.find(f=>f.k==='sheetfx'),bond=f&&afA09GlyphFX.get(f);
 if(!f)return {w,d,l,mode,plan:p.t.uid,pre,castBody,cast,fallback,issued:false};
 const before=glyph(f);
 const begin=AF285_PULLS[0];
 if(mode==='mid-dead')t.hp=0;
 if(mode==='mid-exit')t.lane=(l+1)%3;
 if(mode==='mid-removal')units=units.filter(v=>v!==t);
 elapsed=begin.start+.12;af285PullStep();const midBody=body(),mid=flight(),midGlyph=glyph(f);
 elapsed=begin.end+.000001;af285PullStep();const finished=glyph(f),targetAtFinish=t.x;
 const bite={uid:89,x:t.x-d*.04,lane:l,team,hp:145,maxHp:145,atk:50,heroType:afM58Kind};
 if(mode.startsWith('captured')){units.push(bite);af285Bite(bite,t);}
 if(mode==='post-exit')t.lane=(l+1)%3;
 if(mode==='post-dead')t.hp=0;
 if(mode==='post-wrong-team')t.team=team;
 elapsed+=.1;
 const affected=glyph(f),wire=af285NetFx().find(x=>x.k==='sheetfx')??null;
 const captured=!!t._afp177CaptiveBy;
 if(mode==='captured-release')afp177Release(bite);
 elapsed+=.01;const released=glyph(f);
 const hps=[t.hp,other.hp,wrong.hp,near.hp]; const lastState={targetAtFinish,target:t.x,delayed:t.delayed??null,otherX:other.x,done:bond.done};
 elapsed=f.t0+f.life+.001;const expired=af285NetFx().some(f=>f.k==='sheetfx');
 let mirror=null;
 if(wire){af285ApplyNetFx(JSON.parse(JSON.stringify([wire])));mirror={packet:af285Fx[0],glyph:glyph(af285Fx[0])};}
 return {w,d,l,mode,plan:p.t.uid,pre,castBody,cast,fallback,issued:true,before,midBody,mid,midGlyph,finished,affected,wire,captured,released,hps,lastState,expired,mirror};
}
`;
const cases=[];
const cs=process.argv.slice(2).map(p=>{const c=vm.createContext({console});vm.runInContext(harness+fs.readFileSync(p,'utf8'),c);return c;});
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const mode of ['valid','not-ready','missing-tick','pre-dead','pre-exit','mid-dead','mid-exit','mid-removal','post-dead','post-exit','post-wrong-team','captured','captured-release']){
 const [a,b]=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${d},${l},'${mode}')`,c))));
 assert.equal(a.plan,11);assert.equal(a.pre.frame,12);assert.equal(a.castBody.frame,13);assert.equal(a.cast.rows[0][0],'cast');assert(a.cast.socket);
 if(mode==='not-ready'){assert.equal(a.fallback.socket,null);assert.notDeepEqual(a.fallback.first,a.cast.first);assert(a.fallback.draws>0);}
 if(mode==='missing-tick'){assert(a.fallback.socket.t<a.cast.socket.t);assert.notDeepEqual(a.fallback.first,a.cast.first);assert(a.fallback.draws>0);}
 if(mode.startsWith('pre-'))assert.equal(a.issued,false);
 else{
  assert.equal(a.before.paints,1);assert.equal(a.expired,false);
  if(mode.startsWith('mid-')){assert.equal(a.mid.rows.length,0);assert.equal(a.midGlyph.paints,0);assert.equal(a.finished.paints,0);assert.equal(a.lastState.done,false);}
  else{
   assert.equal(a.mid.rows[0][0],'pull');assert.equal(a.mid.rows[0][1],11);assert.equal(a.finished.paints,1);assert.equal(a.lastState.done,true);
   assert(Math.abs(a.lastState.targetAtFinish-(.50+d*(.16-.063)))<1e-9);
   assert(a.mirror===null||a.mirror.glyph.paints===1);
   if(mode.startsWith('post-')){assert.equal(a.affected.paints,0);assert.equal(a.wire,null);}
  }
  assert.deepEqual(a.hps.slice(1),[100,100,100]);
 }
 if(mode.startsWith('captured')){
  assert(a.captured);assert.equal(a.hps[0],69);assert.equal(a.affected.paints,1);assert(a.wire);
  assert.equal(b.affected.paints,0);assert.equal(b.wire,null);assert.equal(b.mirror,null);
  if(mode==='captured-release'){assert.equal(b.released.paints,1);assert.deepEqual(a.released,b.released);}
  else assert.equal(b.released.paints,0);
  const scrub=x=>Object.fromEntries(Object.entries(x).filter(([k])=>!['affected','wire','mirror','released'].includes(k)));
  assert.deepEqual(scrub(a),scrub(b));
 } else assert.deepEqual(a,b);
 cases.push([a,b]);
}
console.log(JSON.stringify(cases));
