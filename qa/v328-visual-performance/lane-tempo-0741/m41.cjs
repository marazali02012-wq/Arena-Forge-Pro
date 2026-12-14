'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const S=raw.toString('utf8'),id='af37_ates_buyucusu';
function cut(x,y){const i=S.indexOf(x),j=S.indexOf(y,i+x.length);a(i>=0&&j>i,x);return S.slice(i,j);}
const def=cut('AF285_DEFS.af37_ates_buyucusu={','/* ---------- 3. ATEŞ ELEMENTALİ');
const clean=cut('(function(){const n=function(){};for(const k of ["glow", "ring", "burst", "wave"', '\n/* G06:');
const anchor="    af285Emit('ember_ring',u,{x0:x,lane,life:def.ringDelay,a:def.ringR});";
const store="    if(e.at==='body')AFP298_BODYFX.set(u,f);";
const read="  const at = af285At(f.lane, bond ? bond.t.x : f.x0), px = at.px;";
const edits=[
 ['AF285_DEFS.af37_ates_buyucusu={','const afM41RingByCast=new WeakMap(),afM41RingBySheet=new WeakMap();\nAF285_DEFS.af37_ates_buyucusu={'],
 [anchor,'    afM41RingByCast.set(c,{x,lane});\n'+anchor],
 [store,"    if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring)afM41RingBySheet.set(f,ring);}\n"+store],
 [read,"  const ember=f.card==='af37_ates_buyucusu'&&e.s===4?afM41RingBySheet.get(f):null;\n  const at = af285At(ember?.lane??f.lane, ember?.x??(bond ? bond.t.x : f.x0)), px = at.px;"]
];
function rewrite(s){for(const [x,y] of edits)if(s.includes(x)){a.equal(s.split(x).length,2);s=s.replace(x,()=>y);}return s;}
const exact=[
 ['function af285Dir(u)','function af285Allies(u,'],
 ['function af264Hidden(u)','function af264Victims('],
 ['function af285Dmg(u','function af285Stun('],
 ['function af285Burn(u','function af285Later('],
 ['function af327DealDamage(tgt','function af264HealAmount('],
 ['function af285Emit(k','/* ---- yetenek akışı'],
 ['function af285Impact(u,def,c){','function af285Cancel(u,def,why)'],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['function af285Later(delay,fn)','let af291EffectSource'],
 ['const AFP298_META =','const AFP298_IMG ='],
 ['function afp298Emit(u, c, when) {','/* Lav Golemi:']
].map(z=>cut(...z));
const wrapper=cut('  const I = af285Impact; af285Impact = function (u, def, c) { const was','\n})();');
const flush=cut('  for(let i=0;i<AF285_LATER.length;){','  const scan=');
const dispatch=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
const image={naturalWidth:256,naturalHeight:256};
function run(V,P){
 const {side,lane,width,mode,ready}=P,foe=side==='ally'?'enemy':'ally',X=x=>side==='ally'?x:1-x;
 const mk=(uid,team,x,hp=100,l=lane)=>({uid,team,x:X(x),lane:l,hp,maxHp:100,heroType:'fixture'});
 const caster={...mk(1,side,.31),heroType:id,atk:60},t=mk(2,foe,.45),other=mk(3,foe,.47),outside=mk(4,foe,.55),friend=mk(5,side,.455);
 const cross=mk(6,foe,.451,100,(lane+1)%3);
 const units=[caster,t,other,outside,friend,cross],hit=[],dots=[],commands=[],errors=[];
 let depth=0;
 const ctx={globalAlpha:1,save(){depth++;},restore(){depth--;},translate(...x){commands.push(['translate',...x]);},scale(...x){commands.push(['scale',...x]);},drawImage(...x){a.equal(x.shift(),image);commands.push(['sheet',...x]);},
 beginPath(){},fill(){},stroke(){},arc(){},ellipse(...x){commands.push(['ellipse',...x]);},setLineDash(){},
 createRadialGradient(){return {addColorStop(){}};}};
 const E={units,elapsed:1.01,AF264:{assassin:'stealth',earth:'earth'},af264Type:u=>u.heroType,afp179IsBuried:u=>!!u._buried,
 af285Fx:[],af285FxSeq:0,af291EffectSource:null,afA09GlyphFX:new WeakMap(),AF285_LATER:[],AF285_DEFS:{},AF285_VFX:{},AF285_CUE:{},AF222_DRAW:{},window:{},
 LOW_POWER_DEVICE:false,ctx,unitAttackRange:()=>.26,af327Glow(){},AFP298_BODYFX:new WeakMap(),
 afp298Img:s=>ready?image:null,af285Stat(){},af291Effect(){},af291Observe:(u,f)=>f(),af327Incoming:(from,to,n)=>n,
 afpGuildTrackDamage(){},af264CombatEvent:(k,t,src,n)=>hit.push([t.uid,n,t.lane,E.elapsed]),af263MarkCombatReaction(){},af327Text(){},
 af327AddDot:(t,n,dur,kind,team,key,source)=>dots.push([t.uid,n,dur,kind,team,source.uid]),
 matchStats:{damage:0,allyDamageTaken:0,unitDamage:{}},laneX:x=>width*x,laneY:(l,x)=>125+l*53+x/60,af320PxFor:(_kind,l)=>36+l*4,console:{warn:(...v)=>errors.push(v)}};
 const api=vm.runInNewContext((V?rewrite(def):def)+'\n'+clean+'\n'+exact.map(s=>V?rewrite(s):s).join('\n')+'\n'+wrapper+`
 ({a:AF285_DEFS.af37_ates_buyucusu,bot:AFP298_META[4].bot,af285Impact,draw(){${dispatch}},advance(){${flush}},af285NetFx,af285ApplyNetFx})`,E);
 const A=api.a,plan=A.plan(caster);a(plan?.t);
 const c={...plan,lane,data:{}};
 A.onCast(caster,c);
 a.equal(E.af285Fx[0].lane,lane);
 if(mode==='caster-switch'||mode==='both-switch')caster.lane=(lane+1)%3;
 if(mode==='both-switch'||mode==='target-switch')plan.t.lane=(lane+1)%3;
 if(mode==='target-moves')plan.t.x=X(.455);
 if(mode==='caster-switch')caster.x=X(.72);
 if(mode==='full')for(let i=0;i<48;i++)E.AF285_LATER.push({t:9,fn:()=>{}});
 E.elapsed=1.39;api.af285Impact(caster,A,c);
 const ring=E.af285Fx.find(x=>x.k==='ember_ring'),sheet=E.af285Fx.find(x=>x.k==='sheetfx');
 a(ring&&sheet);a.equal(ring.lane,lane);a.equal(sheet.a,4);a.equal(sheet.life,1);
 const frame=t=>{E.elapsed=t;commands.length=0;api.draw();a.equal(depth,0);return commands.map(x=>x.slice());};
 const during=frame(1.90);a.equal(during.filter(k=>k[0]==='sheet').length,Number(ready));
 a(!during.some(k=>k[0]==='ellipse'));
 if(ready){
  const view=V?ring:sheet,tr=during.find(k=>k[0]==='translate'),paint=during.find(k=>k[0]==='sheet');
  a.equal(tr[1],view.x0*width);a(Math.abs(paint[6]-(E.laneY(view.lane,tr[1])+E.af320PxFor('hero',view.lane)*.06-api.bot*paint[8]))<1e-8);
 }
 const payload=JSON.stringify(api.af285NetFx());api.af285ApplyNetFx(JSON.parse(payload));
 const mirror=frame(1.911);
 E.elapsed=2.0401;api.advance();const pillar=E.af285Fx.find(x=>x.k==='fire_pillar');
 if(mode==='full')a(!pillar);else a(pillar?.lane===ring.lane&&pillar.x0===ring.x0);
 const post=frame(2.081);
 a.equal(errors.length,0);
 return {during,mirror,payload,post,position:{ring:[ring.lane,ring.x0],sheet:[sheet.lane,sheet.x0]},mechanics:JSON.stringify({hit,dots,hp:units.map(x=>x.hp)})};
}
let cases=0,wrong=0,same=0,noNewDraw=0;
for(const side of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const mode of ['normal','caster-switch','target-switch','both-switch','target-moves','full'])for(const ready of [false,true]){
 const P={side,lane,width,mode,ready},x=run(false,P),y=run(true,P);
 a.equal(x.mechanics,y.mechanics);a.equal(x.payload,y.payload);a.deepEqual(x.mirror,y.mirror);a.deepEqual(x.post,y.post);
 a.deepEqual(x.during.map(x=>x[0]),y.during.map(x=>x[0]));noNewDraw++;
 if(ready&&(mode==='caster-switch'||mode==='both-switch')){a.notDeepEqual(x.during,y.during);a.notEqual(x.during.find(v=>v[0]==='sheet')[6],y.during.find(v=>v[0]==='sheet')[6]);wrong++;}
 else {a.deepEqual(x.during,y.during);same++;}
 cases++;
}
const pos=edits.map(([x,y])=>{const old=Buffer.from(x),p=raw.indexOf(old);a(p>=0);a.equal(raw.indexOf(old,p+1),-1);return {p,old,next:Buffer.from(y)};}).sort((a,b)=>a.p-b.p);
let cursor=0,pieces=[],rev=[];
for(const e of pos){a(e.p>=cursor);const mid=raw.subarray(cursor,e.p);pieces.push(mid,e.next);rev.push(mid,e.old);cursor=e.p+e.old.length;}
pieces.push(raw.subarray(cursor));rev.push(raw.subarray(cursor));
const variant=Buffer.concat(pieces),rollback=Buffer.concat(rev);a(rollback.equals(raw));
if(process.argv.includes('--write'))fs.writeFileSync('R4-M41-sheet4-anchor.html',variant,{flag:'wx',mode:0o600});
console.log(JSON.stringify({cases,wrong,same,noNewDraw,base:sha(raw),candidate:sha(variant),rollback:sha(rollback),bytes:variant.length,
scope:'Exact late impact wrapper, sheet #4 emitter and dispatcher, actual delayed scheduler and damage dispatcher; mocked Canvas/Image and incoming damage; local detached mirrored FX unchanged; no native/raster/network/push.'},null,2));
