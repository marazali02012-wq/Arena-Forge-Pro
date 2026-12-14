'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
let fixture=fs.readFileSync(process.argv[2],'utf8').split('const base=`')[1].split('\n`;')[0];
fixture=fixture.replace("const afp298Img=()=>({naturalWidth:400,naturalHeight:400});","let ready=true;const afp298Img=()=>ready?({naturalWidth:400,naturalHeight:400}):null;");
fixture+=`
const AF310_CLOUD='cloud',AF310_EARTH='earth';const afA09GlyphFX=new WeakMap(),afA09GlyphLive=()=>true;
let af310AbilityPillRects,af310DenseCaptionMode,af310PinnedCaptionMode;
const af310DenseCaptionRects=[],af310DenseCaptionPins=new WeakMap(),af310RamCaptionRects=[],af310BoneCaptionRects=[],af310ShadowCaptions=[],af310ShadowBadges=[],afBulkFx4Draws=[],AF285_CUE={},afBulkDrawProps=()=>{};
function netCase(w,d,l,mode){
 W=w;elapsed=1;ready=true;af285Fx=[];draws=[];
 const u={uid:7,team:d===1?'ally':'enemy',lane:l,x:.37,hp:100,heroType:kind};
 const fdef=AF285_DEFS[kind];
 const enemy={uid:9,team:d===1?'enemy':'ally',lane:l,x:u.x+d*.25,hp:90,card:{delivery:'arrow'}};
 units=[u,enemy];
 const plan=fdef.plan(u);af285Begin(u,fdef,plan);elapsed=u._af285B;af285BeginCast(u,fdef);
 const f=af285Fx.find(f=>f.k==='sheetfx');f.id=49;
 elapsed+=.1;
 if(mode==='death-local')u.hp=0;
 if(mode==='past-wire')elapsed=f.t0+f.life+.01;
 const source=af285NetFx(),pkt=JSON.parse(JSON.stringify(source));
 const descriptor=pkt.find(n=>n.k==='sheetfx')||null;
 if(mode.startsWith('remote')||mode==='past-wire'){
  units=[];af285ApplyNetFx(pkt);if(mode==='remote-past')elapsed=f.t0+f.life+.01;
  if(mode==='remote-unready')ready=false;
 } else if(mode==='local-unready')ready=false;
 const painted=af285Fx.find(p=>p.k==='sheetfx')||null;
 draws=[];af285Draw();
 return {w,d,l,mode,descriptor,painted,draws,locallyKeyed:!!painted&&painted===f};
}
`;
const cs=process.argv.slice(3).map(p=>{const c=vm.createContext({console});vm.runInContext(fixture+fs.readFileSync(p,'utf8'),c);return c;});
const rows=[];
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])
 for(const mode of ['local-ready','local-unready','death-local','remote-ready','remote-unready','remote-past','past-wire']){
  const call=`netCase(${w},${d},${l},'${mode}')`;
  const results=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(call,c))));
  const [old,current]=results;
  if(mode==='death-local') {assert(old.draws.some(a=>a[0]==='paint'));assert.equal(current.draws.length,0);assert(current.locallyKeyed);}
  else{
   assert.deepEqual(old,current,mode);
   if(mode.endsWith('ready')&&!mode.endsWith('unready'))assert(current.draws.some(a=>a[0]==='paint'));
   if(mode.endsWith('unready')||mode.endsWith('past')||mode==='past-wire')assert.equal(current.draws.length,0);
  }
  if(mode==='remote-ready'){
   const {painted:p,descriptor:n}=current;
   assert(!current.locallyKeyed);
   assert.deepEqual(Object.keys(n).sort(),['a','b','card','id','k','lane','life','t0','team','x0','x1'].sort());
   assert.equal(p.team,n.team==='ally'?'enemy':'ally');assert.equal(p.x0,1-n.x0);assert.equal(p.lane,n.lane);
   assert.equal(current.draws[0][1],w*(1-n.x0));
   for(const key of ['a','b','card','id','k','lane','life','t0'])assert.equal(p[key],n[key]);
  }
  rows.push({old,current});
 }
console.log(JSON.stringify(rows));
