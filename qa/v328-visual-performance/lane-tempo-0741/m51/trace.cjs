'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const fixture=`
const AF285_DEFS={},AF285_VFX={},AF285_WIND=1,AF285_CAST=2,AF285_REC=3,AF285_LIBKEYS=['fx_frost_heal'],AF264={poison:'poison'},
 afA09GlyphFX=new WeakMap(),afA02VineVictims=new WeakMap(),afM53PostImpactOwners=new WeakMap(),afM43HolyOwners=new WeakMap();
const afA09GlyphLive=()=>true,af264Targetable=u=>u.hp>0&&!u._afp177CaptiveBy,af264Buried=()=>false,af264Hidden=()=>false,afp179IsBuried=()=>false;
const af285Stat=()=>{},af291Observe=(u,f)=>f(),af222Ok=()=>false,af285Lite=()=>false;
let elapsed=1,W,units=[],af285Fx=[],draws=[],labels=[],matchStats,af378Heals=[],af378InLoop=false,playing=true,combatTexts=[];
const laneX=x=>W*x,laneY=l=>120+l*45,af320PxFor=()=>40,af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:40});
const af285Emit=(k,u,o)=>{const f={id:af285Fx.length,k,card:u.heroType,team:u.team,lane:u.lane,x0:u.x,x1:u.x,t0:elapsed,...o};af285Fx.push(f);return f;};
const af285FxFrame=(...args)=>draws.push(args),af263MarkCombatReaction=()=>{},af317QuietMinion=u=>!!u.quiet;
const addCombatText=(x,y,txt,color)=>labels.push({x,y,txt,color});
const af317MinionDamage=(u,x,y,txt,color)=>labels.push({uid:u.uid,x,y,txt,color});
const ctx={save(){},restore(){},beginPath(){},moveTo(x,y){draws.push([x,y]);},lineTo(){},closePath(){},fill(){}};
function run(w,d,l,mode){
 W=w;elapsed=1;af285Fx=[];labels=[];matchStats={allyHealed:0,enemyHealed:0};afM51Glow=new WeakMap();af378InLoop=false;af378Heals=[];
 const team=d===1?'ally':'enemy',enemy=d===1?'enemy':'ally';
 const u={uid:4,team,lane:l,x:.46,hp:140,heroType:afM51Kind};
 const m=(uid,gap,hp,extras={})=>({uid,team,lane:l,x:u.x+d*gap,hp,maxHp:100,quiet:true,...extras});
 const t=m(10,.115,20), a=m(11,.125,40), b=m(12,.132,45), foe=m(30,.116,100,{team:enemy}),
 otherLane=m(31,.115,2,{lane:(l+1)%3}),far=m(13,-.01,60);
 const teamMate=m(41,.116,100);
 units=[foe,otherLane,t,a,b,far,teamMate,u];
 function fresh(){for(const v of units)v._vis={x:laneX(v.x)+(v===t?4:v===a?6:v===b?8:v===foe?-6:0),y:laneY(v.lane),px:v===foe?65:36};}
 const def=AF285_DEFS[afM51Kind],p=def.plan(u);af285Begin(u,def,p);elapsed=u._af285B;af285BeginCast(u,def);const c=u._af285C;
 if(mode==='target-exit')t.lane=(l+1)%3;
 if(mode==='target-dead')t.hp=0;
 if(mode==='all-exit')for(const v of [t,a,b,far,teamMate])v.lane=(l+1)%3;
 if(mode==='all-full')for(const v of [t,a,b,far,teamMate])v.hp=v.maxHp;
 if(mode==='caster-exit'){u.lane=(l+1)%3;u.x+=d*.09;}
 if(mode==='queued')af378InLoop=true;
 const before=units.map(v=>[v.uid,v.hp]);
 elapsed=c.hitAt;af285Impact(u,def,c);af285Phase(u,AF285_REC,def.rec);
 let queued=af378Heals.length;
 if(queued){af378InLoop=false;for(const q of af378Heals.splice(0)){const h=af327HealUnit(...q);afM51Commit(q,h);}}
 const after=units.map(v=>[v.uid,v.hp]);
 fresh();elapsed+=.09;draws=[];const stars=afM51Draw();
 function render(f){draws=[];AF285_VFX.lib(f,.15);return draws[0]??null;}
 const impacts=af285Fx.filter(f=>f.k==='lib'&&f.b===515);
 const frames=impacts.map(f=>render(f));const preserved=af285NetFx().filter(f=>f.k==='lib'&&f.b===515);
 const shownT=frames[0], target=mode==='target-exit'||mode==='target-dead'?a:t;
 const expected=[target._vis.x,target._vis.y+2,target._vis.px*1.45];
 if(mode==='lost-after'&&impacts.length){t.hp=0;fresh();}
 if(mode==='captured-after'&&impacts.length){t._afp177CaptiveBy={};fresh();}
 const late=impacts.length?render(impacts[0]):null;
 let mirrors=[];
 if(preserved.length){
  af285ApplyNetFx(JSON.parse(JSON.stringify(preserved)));
  const first=af285Fx[0], mirrTeam=first.team;
  const wrongRemote=m(404,0,100,{team, x:first.x0,lane:l,_vis:{x:w*first.x0-7,y:laneY(l),px:70}});
  units=[wrongRemote];
  mirrors=af285Fx.map(f=>({desc:f,draw:render(f)}));
 }
 return {w,d,l,mode,plan:p.t.uid,cast:c.t.uid,before,after,queued,stars,labels,stats:matchStats,impacts,frames,wire:preserved,shownT,expected,late,mirrors};
}
`;
const cs=process.argv.slice(2).map(p=>{const c=vm.createContext({console});vm.runInContext(fixture+fs.readFileSync(p,'utf8'),c);return c;});
const rows=[];
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const mode of ['valid','target-exit','target-dead','all-exit','all-full','caster-exit','queued','lost-after','captured-after']){
 const [a,b]=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${d},${l},'${mode}')`,c))));
 assert.equal(a.plan,10);assert.equal(a.cast,10);
 assert.deepEqual(a.before,b.before);assert.deepEqual(a.after,b.after);assert.deepEqual(a.labels,b.labels);assert.deepEqual(a.stats,b.stats);assert.deepEqual(a.queued,b.queued);assert.deepEqual(a.stars,b.stars);
 assert(a.labels.every(x=>x.uid!==30&&x.uid!==31));
 assert.deepEqual(a.impacts,b.impacts);assert.deepEqual(a.wire,b.wire);
 if(mode==='all-exit'||mode==='all-full'){assert.deepEqual(a.before,a.after);assert(a.impacts.length===0);assert(a.labels.length===0);}
 else if(mode==='queued'){assert.equal(a.impacts.length,0);assert(a.queued>0&&a.labels.length>0&&a.stars.length>0);}
 else{
  assert(a.impacts.length>0);
  assert.deepEqual([b.shownT[2],b.shownT[3],b.shownT[4]],b.expected);
  assert.notDeepEqual([a.shownT[2],a.shownT[3],a.shownT[4]],a.expected);
  assert(Math.abs(b.mirrors[0].draw[2]-(1-b.wire[0].x0)*w)<1e-9);assert.equal(b.mirrors[0].draw[4],58);
  assert(a.mirrors[0].draw[2]!==b.mirrors[0].draw[2]);
  assert.equal(b.labels[0].uid,['target-exit','target-dead'].includes(mode)?11:10);
  if(mode==='lost-after'||mode==='captured-after')assert.equal(b.late,null);
  else assert.deepEqual(b.late,b.shownT);
 }
 rows.push({a,b});
}
console.log(JSON.stringify(rows));
