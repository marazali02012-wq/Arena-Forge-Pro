const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const varieties=['decoy-first','owner-first','queued','moves-near','moves-far','owner-removed','owner-dies','owner-wrong-lane','invalid-target','mirror-copy','foreign-card-control','wind-control'];
const boilerplate=`
let elapsed=10, units=[], matchStats={}, af378InLoop=false, af378Heals=[];
let af285Fx=[], af285FxSeq=0, LOW_POWER_DEVICE=false, frames=[];
const AF264={poison:'p'},AF285_DEFS={},AF285_VFX={},AF285_LIBKEYS=['fx_holy_light','fx_fire_shield','fx_302_ice','fx_vines12'];
const afA02VineVictims=new WeakMap(),afM22BreakOwners=new WeakMap();
function afp179IsBuried(u){return !!u.buried}
function af263MarkCombatReaction(){}
function af327Text(){}
function af285At(lane,x){return {x:Math.round(x*1000),y:50+70*lane,px:66,recipient:'ground'}}
function af285Pos(u){return {x:Math.round(u.x*1000)+u.offset,y:50+70*u.lane-u.offset,px:u.size,recipient:u.id}}
function af285FxFrame(name,frame,x,y,size,alpha,enemy){frames.push({name,frame,x,y,size,alpha,enemy})}
`;
const test=`
function test(c){
 const dir=c.team==='ally'?1:-1;
 const a={id:'recipient',x:.5,lane:c.lane,team:c.team,hp:36,maxHp:100,offset:0,size:54,dots:{burn:{until:15}}};
 const d={id:'decoy',x:a.x+dir*.005,lane:c.lane,team:c.team==='ally'?'enemy':'ally',hp:74,maxHp:100,offset:0,size:101,dots:{}};
 const o={id:'splash',x:a.x+dir*.031,lane:c.lane,team:c.team,hp:41,maxHp:100,offset:0,size:44,dots:{}};
 const u={id:'caster',heroType:'af37_isik_sifacisi',x:a.x-dir*.113,lane:c.lane,team:c.team,hp:100,maxHp:100,offset:0,size:44,dots:{}};
 units=c.kind==='owner-first'?[a,d,o,u]:[d,a,o,u];
 const spell=AF285_DEFS.af37_isik_sifacisi;
 const cast={t:a,lane:c.lane,x:a.x};
 if(c.kind==='invalid-target')cast.lane=(c.lane+1)%3;
 if(c.kind==='queued')af378InLoop=true;
 if(c.kind==='foreign-card-control')af285LibEmit({...u,heroType:'other'},'fx_holy_light',a.x,a.lane,.75,4,11,1.55);
 else if(c.kind==='wind-control')spell.onWind(u,cast);
 else spell.impact(u,cast);
 const scheduled=af378Heals.map(r=>[r[0].id,r[1],r[2].id]);
 af378InLoop=false;for(const p of af378Heals)af327HealUnit(...p);
 const f=af285Fx[0];const initialGround=f?af285At(f.lane,f.x0):null;
 if(c.kind==='moves-near')a.x+=dir*.008;
 if(c.kind==='moves-far')a.x+=dir*.020;
 if(c.kind==='owner-removed')units=units.filter(v=>v!==a);
 if(c.kind==='owner-dies')a.hp=0;
 if(c.kind==='owner-wrong-lane')a.lane=(a.lane+1)%3;
 if(f)AF285_VFX.lib(c.kind==='mirror-copy'?{...f}:f,.35);
 return {mechanics:{hp:[a.hp,d.hp,o.hp,u.hp],dots:Object.keys(a.dots),queued:scheduled,stats:matchStats,event:f||null},paint:frames[0]||null,
  ref:{recipient:af285Pos(a),decoy:af285Pos(d),ground:initialGround}};
}
test(input)
`;
const crypto=require('node:crypto');
assert.equal(process.argv.length,4,'Usage: node check.cjs ORIGINAL_SNIPPET CANDIDATE_SNIPPET');
const src1=fs.readFileSync(process.argv[2],'utf8'),src2=fs.readFileSync(process.argv[3],'utf8');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
assert.equal(sha(src1),'2561621d38ce738e9c55035f17e043b0e927bd8e9ab6f24e52c0061e9c1bc030');
assert.equal(sha(src2),'800baaaf7b90b438cf70864fe41e36f6e190eac72ecdc44b1488fb52e1253c0e');
function run(s,input){return JSON.parse(JSON.stringify(vm.runInNewContext(boilerplate+s+test,{input},{timeout:2000})));}
const rows=[];
for(const width of [740,800])for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const kind of varieties){
 const c={width,team,lane,kind};const a=run(src1,c),b=run(src2,c);
 assert.deepEqual(a.mechanics,b.mechanics);
 const label=(x,who)=>{const p=x.ref[who];assert(p&&x.paint,who);assert.equal(x.paint.x,p.x);assert.equal(x.paint.y,p.y+2);assert(Math.abs(x.paint.size-p.px*1.55)<1e-9)};
 switch(kind){
 case 'decoy-first':case 'moves-near':case 'queued':
  label(a,'decoy');label(b,'recipient');break;
 case 'owner-first':
  label(a,'recipient');label(b,'recipient');break;
 case 'moves-far':case 'owner-removed':case 'owner-dies':case 'owner-wrong-lane':case 'mirror-copy':
  label(a,'decoy');label(b,'ground');break;
 case 'foreign-card-control':case 'wind-control':
  assert.deepEqual(a.paint,b.paint);label(b,'decoy');break;
 case 'invalid-target':assert.equal(a.paint,null);assert.equal(b.paint,null);break;
 }
 const valid=['decoy-first','owner-first','queued','moves-near','moves-far','owner-removed','owner-wrong-lane','mirror-copy'].includes(kind);
 if(valid){assert.deepEqual(b.mechanics.hp,[54,74,47,100]);assert.deepEqual(b.mechanics.dots,[]);}
 if(a.paint&&b.paint)assert.deepEqual([a.paint.frame,a.paint.enemy,a.paint.alpha],[b.paint.frame,b.paint.enemy,b.paint.alpha]);
 rows.push({...c,stock:a.paint,candidate:b.paint});
}
console.log(JSON.stringify({qualification:'isolated exact-source JS with deterministic synthetic actor and projection test harness; widths labels only; no battle/render image acceptance',pairs:rows.length,mechanical_mismatches:0,old_misbinds:rows.filter(o=>['decoy-first','moves-near','queued','moves-far','owner-removed','owner-dies','owner-wrong-lane','mirror-copy'].includes(o.kind)).length,candidate_misbinds:0,rows},null,2));
