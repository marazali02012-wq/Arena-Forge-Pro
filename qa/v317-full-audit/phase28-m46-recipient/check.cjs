const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const keys=['decoy-first','owner-first','moves-near','moves-far','owner-removed','owner-dies','owner-wrong-lane','mirror-copy','immune','barrier','invalid-lane','dead-from-hit','shield-valid','poison-existing','foreign-card-control','flight-only','wind-frame-control','caster-cross-lane'];
const env=`
let elapsed=10,units=[],af285Fx=[],af285FxSeq=0,LOW_POWER_DEVICE=false,frames=[],damageCalls=[],flights=[];
const AF264={poison:'p'},AF285_DEFS={},AF285_VFX={},AF285_LIBKEYS=['fx_poison_flask','fx_holy_light','fx_vines12','fx_fire_shield'];
const afA02VineVictims=new WeakMap(),afM22BreakOwners=new WeakMap();let af291EffectSource=true;
function af285At(lane,x){return {x:Math.round(x*1000),y:50+70*lane,px:66}}
function af285Pos(u){return {x:Math.round(u.x*1000),y:50+70*u.lane,px:u.size}}
function af264Targetable(v){return !v.inv} function af264Buried(v){return !!v.buried} function af264Hidden(v){return !!v.hidden}
function af285Stat(){} function af291Effect(){} function af285Bolt(u,c,t,f,sc){flights.push([u.id,c.t.id,t,f,sc])}
function af327DealDamage(t,a,o){damageCalls.push([t.id,a,o.kind]);const s=Math.min(t.shield||0,a);t.shield=(t.shield||0)-s;const d=Math.min(a-s,t.hp);t.hp-=d;return d;}
function af285FxFrame(name,frame,x,y,size,alpha,enemy){frames.push({name,frame,x,y,size,alpha,enemy})}
`;
const fixture=`
function run(o){
 const dir=o.team==='ally'?1:-1,op=o.team==='ally'?'enemy':'ally';
 const t={id:'victim',team:op,x:.50,lane:o.lane,hp:80,maxHp:100,size:54,dots:{}};
 const d={id:'decoy',team:o.team,x:.50+dir*.005,lane:o.lane,hp:100,maxHp:100,size:101};
 const u={id:'caster',heroType:'af37_zehirci',team:o.team,x:.50-dir*.19,lane:o.lane,hp:100,maxHp:100,size:44,atk:100};
 units=o.kind==='owner-first'?[t,d,u]:[d,t,u];
 const c={t,lane:t.lane,x:t.x,data:{}};
 if(o.kind==='immune')t.immuneUntil=20;if(o.kind==='barrier')t.isBarrier=true;
 if(o.kind==='invalid-lane')t.lane=(o.lane+1)%3;if(o.kind==='dead-from-hit')t.hp=4;
 if(o.kind==='shield-valid')t.shield=70;
 if(o.kind==='poison-existing')t.dots.poison={key:'other',until:16,dps:9,source:null};
 const sp=AF285_DEFS.af37_zehirci;
 if(o.kind==='foreign-card-control')af285LibEmit({...u,heroType:'other'},'fx_poison_flask',t.x,o.lane,.62,3,11,1.3);
 else if(o.kind==='wind-frame-control')af285LibEmit(u,'fx_poison_flask',t.x,o.lane,.62,0,2,1.3);
 else {
  sp.onCast(u,c);
  if(o.kind==='caster-cross-lane'){u.lane=(o.lane+1)%3;u.x=.02;}
  if(o.kind!=='flight-only')sp.impact(u,c);
 }
 const f=af285Fx[0], ground=f?af285At(f.lane,f.x0):null;
 if(o.kind==='moves-near')t.x+=dir*.008;if(o.kind==='moves-far')t.x+=dir*.020;
 if(o.kind==='owner-removed')units=units.filter(x=>x!==t);
 if(o.kind==='owner-dies')t.hp=0;
 if(o.kind==='owner-wrong-lane')t.lane=(o.lane+1)%3;
 if(f)AF285_VFX.lib(o.kind==='mirror-copy'?{...f}:f,.35);
 const dot=t.dots.poison;
 return {mechanics:{hp:t.hp,shield:t.shield||0,damageCalls,flights,dot:dot?[dot.dps,dot.until,dot.key,dot.source?.id||null]:null,ev:f||null},paint:frames[0]||null,ref:{victim:af285Pos(t),decoy:af285Pos(d),ground}};
}
run(input)`;
const crypto=require('node:crypto');
assert.equal(process.argv.length,4,'Usage: node check.cjs ORIGINAL_SNIPPET CANDIDATE_SNIPPET');
const stock=fs.readFileSync(process.argv[2],'utf8'),candidate=fs.readFileSync(process.argv[3],'utf8');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
assert.equal(sha(stock),'794fd7cc6d9cb73f36f347b822e6e78140a031326dd18c93586f709315bfe9b9');
assert.equal(sha(candidate),'ac1e1f736dc656041695e4dbe61f8e228274500461e986b0de44adbf7de91826');
function run(src,input){return JSON.parse(JSON.stringify(vm.runInNewContext(env+src+fixture,{input},{timeout:2000})));}
const rows=[], red=[];
for(const width of [740,800])for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const kind of keys){
 const c={width,team,lane,kind},a=run(stock,c),b=run(candidate,c);
 assert.deepEqual(a.mechanics,b.mechanics);
 function anchor(r,k){const expected=r.ref[k],pa=r.paint;assert(expected&&pa,k);assert.equal(pa.x,expected.x);assert.equal(pa.y,expected.y+2);assert(Math.abs(pa.size-expected.px*1.3)<1e-9)}
 if(['decoy-first','moves-near','shield-valid','poison-existing','caster-cross-lane'].includes(kind)){anchor(a,'decoy');anchor(b,'victim');red.push(kind)}
 else if(['moves-far','owner-removed','owner-dies','owner-wrong-lane','mirror-copy'].includes(kind)){anchor(a,'decoy');anchor(b,'ground');red.push(kind)}
 else if(kind==='owner-first'){anchor(a,'victim');anchor(b,'victim')}
 else if(['immune','barrier','invalid-lane','dead-from-hit','flight-only'].includes(kind)){assert.equal(a.paint,null);assert.equal(b.paint,null)}
 else {assert.deepEqual(a.paint,b.paint);anchor(b,'decoy')}
 if(a.paint&&b.paint)assert.deepEqual([a.paint.frame,a.paint.enemy,a.paint.alpha],[b.paint.frame,b.paint.enemy,b.paint.alpha]);
 if(['decoy-first','owner-first','moves-near','moves-far','owner-removed','owner-wrong-lane','mirror-copy','caster-cross-lane'].includes(kind))assert.deepEqual(b.mechanics.dot,[2.7,13,'af37_zehirci','caster']);
 if(kind==='shield-valid'){assert.equal(b.mechanics.hp,80);assert.equal(b.mechanics.shield,24);assert.deepEqual(b.mechanics.dot,[2.7,13,'af37_zehirci','caster'])}
 if(kind==='poison-existing')assert.deepEqual(b.mechanics.dot,[9,16,'other',null]);
 rows.push({...c,stock:a.paint,candidate:b.paint,bottle_emitted:!!b.paint});
}
console.log(JSON.stringify({scope:'isolated exact-source JS with synthetic actor projection, simplified damage sink and projectile observer; widths are labels only; no browser/snapshot/server acceptance',pairs:rows.length,mechanic_mismatches:0,old_wrong_anchors:red.length,new_wrong_anchors:0,rows},null,2))
