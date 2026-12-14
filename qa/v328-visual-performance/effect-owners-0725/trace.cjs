'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const base=`
const kind='afn_sedef_pervane', AF285_WIND=1,AF285_CAST=2,AF285_REC=3,AF285_IDLE=0,AF285_DEFS={},AF285_VFX={},AFP298_META={},window={};
let units=[],af285Fx=[],elapsed=1,W=740,draws=[],sprites=[],af285Scan=0,playing=true;
const AF285_LATER=[],af285Sim=()=>true,af285PoolStep=()=>{},af285PullStep=()=>{},af285ClockStep=()=>{},af285Def=u=>AF285_DEFS[u.heroType];
const has=x=>x===kind,motion=new WeakMap(),frames=8,preload=()=>{},afFLStep=()=>false,afFLOffset=()=>0,afBulkDrawAtlas=()=>null,afBulkExtraPose=()=>null;
const drawFrame=(ctx,type,state,frame,x,y,px,team)=>{let g=geometry[type];sprites.push({state,frame,x,y,team,lift:g.hover*px});return true;};
const laneX=x=>x*W,laneY=l=>120+l*45,af320PxFor=()=>40,af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:40});
const af264Targetable=u=>u.hp>0&&!u.hidden,af264Buried=u=>!!u.buried,af264Hidden=u=>!!u.hidden,afp179IsBuried=u=>!!u.buried,
 af285Stat=()=>{},af291Observe=(u,f)=>f(),af222Ok=()=>false,af291Effect=()=>{},af285Finish=u=>{u._af285S=0;u._af285C=null;},af285Cancel=af285Finish,
 af290Unit=u=>u.card??null,af323Style=()=>null;
const af285Emit=(k,u,o)=>{const f={k,card:u.heroType,team:u.team,lane:u.lane,x0:u.x,x1:u.x,t0:elapsed,...o};af285Fx.push(f);return f;};
const af285Effect=(u,k,x,life,a,b)=>af285Emit(k,u,{x0:x,life,a,b});
const afp298Img=()=>({naturalWidth:400,naturalHeight:400});
const ctx={save(){},restore(){},translate(x,y){draws.push(['translate',x,y]);},scale(x,y){draws.push(['scale',x,y]);},drawImage(...args){draws.push(['paint',...args.slice(1)]);}};
window.__AF285Pose=u=>{const P=af285PoseOf(u);if(!P)return null;return {state:'attack',frame:P.s===AF285_WIND?Math.min(2,Math.floor(P.p*3)):P.s===AF285_CAST?3+Math.min(2,Math.floor(P.p*3)):6+Math.min(1,Math.floor(P.p*2))};};
function run(w,d,l,mode){
 W=w;elapsed=1;draws=[];sprites=[];af285Fx=[];
 const u={team:d===1?'ally':'enemy',uid:8,heroType:kind,lane:l,hp:120,x:.5,_af285R:Infinity};
 const melee={team:d===1?'enemy':'ally',uid:9,lane:l,hp:75,x:.5+d*.06,card:{delivery:'melee'}};
 const shooter={team:melee.team,uid:10,lane:l,hp:95,x:.5+d*.20,card:{delivery:'arrow'}};
 const own={team:u.team,uid:11,lane:l,hp:100,x:.5+d*.01,card:{delivery:'arrow'}};
 units=[melee,shooter,own,u];
 function body(){draw(u,ctx,elapsed,laneX(u.x),laneY(u.lane),40);return sprites.at(-1);}
 const idle=body();u.x+=d*.044;const walk=body(),pause=body();
 if(mode==='wrong-lane')shooter.lane=(l+1)%3;
 if(mode==='behind')shooter.x=u.x-d*.1;
 if(mode==='melee-only')shooter.card.delivery='melee';
 if(mode==='friendly')shooter.team=u.team;
 const def=AF285_DEFS[kind],plan=def.plan(u);
 if(!plan)return {w,d,l,mode,idle,walk,pause,plan:null};
 af285Begin(u,def,plan);elapsed=u._af285B;af285BeginCast(u,def);
 const castBody=body(),f=af285Fx.find(f=>f.k==='sheetfx');
 const capture=(fx=f)=>{draws=[];AF285_VFX.sheetfx(fx,.18);return draws;};
 const cast=capture();
 elapsed+=.08;
 if(mode==='death')u.hp=0;
 if(mode==='removed')units=units.filter(v=>v!==u);
 if(mode==='hidden')u.hidden=true;
 if(mode==='captured')u._afp177CaptiveBy={};
 if(mode==='buried')u.buried=true;
 if(mode==='ghost')u._afBattleGhost=true;
 if(mode==='moved'){u.x+=d*.015;u.lane=(l+1)%3;}
 if(mode==='replaced')AFP298_BODYFX.set(u,{});
 af285Step(.08);
 const affected=capture(), x=f.x0;
 if(mode!=='valid'&&mode!=='moved')return {w,d,l,mode,plan:plan.t.uid,idle,walk,pause,castBody,cast,affected,x,cc:u._af285S};
 const hp=[u.hp,melee.hp,shooter.hp];
 elapsed=u._af285B; const hitAt=elapsed;af285Step(.10);
 const guarded=u._af285FanUntil;
 const friendly=af285Deflect(own,u), ground=af285Deflect(melee,u), first=af285Deflect(shooter,u);
 elapsed=hitAt+1.799; const early=af285Deflect(shooter,u);
 elapsed=hitAt+1.801; const later=af285Deflect(shooter,u);
 elapsed=guarded; const expired=af285Deflect(shooter,u);
 return {w,d,l,mode,idle,walk,pause,plan:plan.t.uid,castBody,cast,affected,x,hitAt,guarded,hp,after:[u.hp,melee.hp,shooter.hp],friendly,ground,first,early,later,expired,bursts:af285Fx.filter(x=>x.k==='ability_burst').map(x=>[x.x0,x.lane])};
}
`;
const scripts=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));
const cs=scripts.map(s=>{const c=vm.createContext({console});vm.runInContext(base+s,c);return c;});
const rows=[];
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const mode of ['valid','moved','wrong-lane','behind','melee-only','friendly','death','removed','hidden','captured','buried','ghost','replaced']){
 const call=`run(${w},${d},${l},'${mode}')`;
 const [a,b]=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(call,c))));
 assert.equal(a.idle.state,'idle');assert.equal(a.walk.state,'walk');assert.deepEqual(a.walk,a.pause);assert.equal(a.walk.lift,0);
 if(['wrong-lane','behind','melee-only','friendly'].includes(mode)){assert.equal(a.plan,null);assert.deepEqual(a,b);}
 else {
  assert.equal(a.plan,8);assert.equal(a.castBody.state,'attack');assert(a.cast.some(x=>x[0]==='paint')); assert.deepEqual(a.cast,b.cast);
  assert.equal(a.cast.some(x=>x[0]==='scale'),d<0);
  if(mode==='valid'||mode==='moved'){
   assert.deepEqual(a,b);assert(a.affected.some(x=>x[0]==='paint'));assert(Math.abs(a.guarded-a.hitAt-3)<1e-8);
   assert.deepEqual([a.friendly,a.ground,a.first,a.early,a.later,a.expired],[false,false,true,false,true,false]);
   assert.deepEqual(a.hp,a.after);
   if(mode==='moved'){assert(a.affected[0][1]!==a.cast[0][1]);assert(a.affected.at(-1)[6]!==a.cast.at(-1)[6]);}
  }else{
   assert(a.affected.some(x=>x[0]==='paint'));assert.equal(b.affected.length,0);
  }
 }
 rows.push({a,b});
}
console.log(JSON.stringify(rows));
