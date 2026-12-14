'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const fixture=`
const AF285_DEFS={},AF285_VFX={},AF285_WIND=1,AF285_CAST=2,AF285_REC=3,AFP298_META={},afA09GlyphFX=new WeakMap();
const afA09GlyphLive=()=>true,af264Targetable=u=>u.hp>0&&!u._afp177CaptiveBy,af264Buried=()=>false,af264Hidden=()=>false,afp179IsBuried=()=>false;
const af285Stat=()=>{},af291Observe=(u,f)=>f(),af222Ok=()=>false,af285Lite=()=>false;
let elapsed=1,W,units=[],af285Fx=[],draws=[];
const kind='afn_mantar_davulcusu',laneX=x=>W*x,laneY=l=>120+l*45,af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:40});
const af285Emit=(k,u,o)=>{const f={id:af285Fx.length,k,card:u.heroType,team:u.team,lane:u.lane,x0:u.x,x1:u.x,t0:elapsed,...o};af285Fx.push(f);return f;};
const af285Effect=(u,k,x,life,a,b)=>af285Emit(k,u,{x0:x,life,a,b});
const afp298Img=()=>({naturalWidth:400,naturalHeight:400});
const ctx={globalAlpha:1,save(){},restore(){},beginPath(){},moveTo(x,y){draws.push([x,y]);},lineTo(){},closePath(){},fill(){},translate(x,y){draws.push(['translate',x,y]);},scale(x,y){draws.push(['scale',x,y]);},drawImage(...args){draws.push(['image',...args.slice(1)]);}};
function run(w,d,l,mode){
 W=w;elapsed=1;af285Fx=[];
 const team=d===1?'ally':'enemy',enemy=d===1?'enemy':'ally';
 const u={uid:4,team,lane:l,x:.45,hp:140,heroType:kind,facingDir:d,_vis:{x:w*.45,y:laneY(l),px:40}};
 const similar={uid:5,team,lane:l,x:.45-.04*d,hp:140,heroType:kind,facingDir:d};
 const a=[.08,.09,.10,.11,.12].map((gap,i)=>({uid:20+i,team,lane:l,x:u.x+d*gap,hp:100}));
 const wrong={uid:33,team,lane:(l+1)%3,x:u.x+d*.04,hp:100};
 const barrier={uid:34,team,lane:l,x:u.x+d*.03,hp:100,isBarrier:true};
 const foe={uid:40,team:enemy,lane:l,x:u.x+d*.19,hp:125};
 units=[wrong,barrier,...a,foe,u];
 if(mode==='no-threat')foe.lane=(l+1)%3;
 const def=AF285_DEFS[kind], plan=def.plan(u);
 if(!plan)return {w,d,l,mode,plan:null};
 af285Begin(u,def,plan);
 elapsed+=.15;draws=[];const mallet=afBulkDrawProps(u),malletPaint=draws.length;const wind=af285Fx[0];
 elapsed=u._af285B;af285BeginCast(u,def);const c=u._af285C;
 if(mode==='ally-exit')a.forEach(t=>t.lane=(l+1)%3);
 if(mode==='ally-death')a.forEach(t=>t.hp=0);
 if(mode==='caster-exit'){u.lane=(l+1)%3;u.x+=d*.09;}
 // A real second drummer's cast is prepared before and lands first at this same tick,
 // or 0.2s earlier to provide a genuine equal-tempo duration extension.
 if(mode.startsWith('double-')){
  units=[wrong,barrier,...a,foe,similar];let p=def.plan(similar);af285Begin(similar,def,p);
  elapsed=similar._af285B;af285BeginCast(similar,def);
  elapsed=c.hitAt-(mode==='double-later'?.2:0);af285Impact(similar,def,similar._af285C);
  units=[wrong,barrier,...a,foe,u];
 }
 const serialBefore=af285Fx.length, before=a.map(t=>[t._af267Tempo??null,t._af267TempoUntil??null]);
 const hps=a.map(t=>t.hp);elapsed=c.hitAt;af285Impact(u,def,c);
 const after=a.map(t=>[t._af267Tempo??null,t._af267TempoUntil??null]);
 const own=af285Fx.slice(serialBefore);const raw=own.find(t=>t.k==='sheetfx');
 const time=elapsed;
 let mirror=null;
 if(raw){
  const wire=af285NetFx().find(f=>f.k==='sheetfx'&&f.id===raw.id);
  af285ApplyNetFx(JSON.parse(JSON.stringify([wire])));const f=af285Fx[0];
  draws=[];AF285_VFX.sheetfx(f,.25);mirror={loc:draws[0],frame:draws.at(-1),lane:f.lane,life:f.life};
  elapsed=time+raw.life+.001;if(af285NetFx().some(p=>p.k==='sheetfx'))throw Error('late ground sheet');
 }
 const end=afBulkDrawProps(u);
 return {w,d,l,mode,plan:plan.t.uid,mallet,malletPaint,wind,own,before,after,hps,afterHp:a.map(t=>t.hp),mirror,end,wrong:wrong._af267Tempo??null,barrier:barrier._af267Tempo??null,foe:foe._af267Tempo??null};
}
`;
const cs=process.argv.slice(2).map(p=>{const c=vm.createContext({console});vm.runInContext(fixture+fs.readFileSync(p,'utf8'),c);return c;});
const rows=[];
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])
 for(const mode of ['valid','no-threat','ally-exit','ally-death','caster-exit','double-same','double-later']){
 const [a,b]=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${d},${l},'${mode}')`,c))));
 if(mode==='no-threat'){assert.equal(a.plan,null);assert.deepEqual(a,b);}
 else{
  assert.equal(a.plan,20);assert(Math.sign(a.mallet[1]-w*.45)===d);assert(a.malletPaint>0);assert.equal(a.end,null);
  assert.deepEqual(a.before,b.before);assert.deepEqual(a.after,b.after);assert.deepEqual(a.hps,a.afterHp);assert.deepEqual(a.hps,b.afterHp);
  assert.equal(a.wrong,null);assert.equal(a.barrier,null);assert.equal(a.foe,null);
  assert.deepEqual(a.wind,b.wind);
  if(['ally-exit','ally-death','double-same'].includes(mode)){
   assert.deepEqual(a.before,a.after);assert.equal(a.own.filter(f=>f.k==='sheetfx').length,1);assert.deepEqual(b.own,a.own.filter(f=>f.k!=='sheetfx'));
   assert.equal(a.own.filter(f=>f.k==='ability_burst').length,mode==='double-same'?4:0);
  } else{
   assert.deepEqual(a,b);assert(a.after.slice(0,4).every(([v,t])=>v===.73&&Number.isFinite(t)));assert.deepEqual(a.after[4],[null,null]);
   if(mode==='double-later')assert(a.after[0][1]>a.before[0][1]);
   assert.equal(a.own.filter(f=>f.k==='ability_burst').length,4);assert.equal(a.own.filter(f=>f.k==='sheetfx').length,1);
   assert.equal(a.mirror.loc[1],w*(1-.45));assert.equal(a.mirror.lane,l);assert.equal(a.mirror.life,1.2);
  }
 }
 rows.push({a,b});
}
console.log(JSON.stringify(rows));
