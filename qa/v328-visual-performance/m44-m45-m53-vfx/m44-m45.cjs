'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),crypto=require('crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const p=process.argv[2]||'-',src=fs.readFileSync(p==="-"?0:p);
function cut(x,y){const i=src.indexOf(x),j=src.indexOf(y,i+x.length);a(i>=0&&j>i,x);return src.subarray(i,j).toString();}
const M45='af37_ruh_cagirici',M44='af37_nekromanci',skeleton='af37_iskelet_savasci';
const defs= [
 ['function laneY(l,x){','function poly('],
 ['function af332Summon(', '/* ---------------- rakip kahraman'],
 ['function af327Fx(f){','function af327Ring('],
 ['function af331CombatUnitCount(){','let lastHeroFallNotice'],
 ['var AF285_SOULS=[];', 'for(const [type,def] of Object.entries(AF285_DEFS)){'],
 ['AF285_DEFS.af37_ruh_cagirici={','AF285_DEFS.af37_samuray={'],
 ['function af285Effect(u,key','function af285Bolt('],
 ['function af285Emit(k','function af285NetFx('],
 ['function af285PoseOf(u){','function af285PoseDX(']];
const ability=cut("    const abilityFx=(af327S?.fx||[])","    const flagState=");
const wire=cut("function af285NetFx(){","function af285ApplyNetFx(");
const drawOrder=cut("af320BodyOrder.forEach(u=>","af316DrawGraves();");
a(drawOrder.indexOf("drawHero(u)")<drawOrder.indexOf("af327DrawFx();"));
a(drawOrder.indexOf("af327DrawFx();")<drawOrder.indexOf("af285Draw();"));
const wireSupport={blinkNativeLegacy:true,blinkAbilityChannel:false,blinkAf285Channel:false,bodyBeforeBlink:true};
const code=defs.map(x=>cut(...x)).join('\n');
const legacy=cut("  if(k==='blink'){const [x,y]=af327Pt", "  if(k==='zap')");
const remove=src.indexOf('function(){};for(const k of ["glow", "ring", "burst", "wave"');a(remove>=0);
const AFX=cut('spell(f){','\n function resolved(');
a(!AFX.includes("f.kind==='blink'"));a(!AFX.includes('blink'));
/* exact deployment-local presentation delta; no network changes */
const operations=[
 ['i,requestedX=null){','i,requestedX=null,birthX=null){'],
 ["af327Fx({kind:'blink',lane,x0:x,life:.6,color:'#a6ff9c'});","af327Fx({kind:'blink',lane,x0:birthX??x,life:.6,color:'#a6ff9c'});"],
 ["u.lane,life,hpMul,atkMul,0,at);","u.lane,life,hpMul,atkMul,0,at,at);"]
];
let candidate=code;for(const [x,y] of operations){a.equal(candidate.split(x).length,2);candidate=candidate.replace(x,y);}
function one(cfg,source){
 const {side,l,W,mode,x0,low}=cfg,dir=side==='ally'?1:-1,lf=side==='ally'?x0:1-x0;
 const caster={heroType:mode==='m45'||mode==='full'||mode==='one'||mode==='skip'?M45:M44,team:side,lane:l,x:lf,hp:109,maxHp:109,_af285S:1,_af285A:1,_af285B:1.5};
 let depth=0,depthPeak=0;
 const units=[caster],spells=[],fx=[],heals=[],rings=[],rects=[],stats={};
 const cap=mode==='full'?36:mode==='one'?35:0;
 for(let j=1;j<cap;j++)units.push({hp:180,x:.40+j*.002,lane:(l+1)%3,team:side});
 if(mode==='heal')units.push({heroType:'wounded',team:side,lane:l,x:lf-dir*.045,hp:22,maxHp:100});
 const E={MAX_UNITS:36,AF285_DEFS:{},units,LOW_POWER_DEVICE:low, elapsed:1.25,af327S:{fx:spells},af285Fx:fx,af285FxSeq:0,matchStats:stats,AFX:{spell(){}},af332B:null,af332AbilMul:x=>x.abilMul,af330Rand:()=>.4,
 af285Dir:u=>u.team==='ally'?1:-1,af285Front:()=>[{}],af285Wounded:()=>units.filter(v=>v.heroType==='wounded'),
 af327HealUnit:(v,n)=>{heals.push([v.x,n]);v.hp+=n;return n;},W,H:360,af310DragonLayout:null,AF_LANE_CENTERS:[.315,.5,.685],afA09GlyphFX:new WeakMap(),af327Ring:(...v)=>rings.push(v),
 af320PxFor:()=>42,ctx:{globalAlpha:1,save(){depth++;depthPeak=Math.max(depthPeak,depth);},restore(){a(depth>0);depth--;},createLinearGradient(){return {addColorStop(){}}},fillRect(...v){rects.push(v);}},
 findHeroicDeploymentX:()=>.32,af329DeployX:()=>.68,HERO_INFO:{[skeleton]:{hp:69,speed:.095,mass:.68,power:1,atk:15,period:1}}};
 const API=vm.runInNewContext(source+'\n'+wire+'\n({AF285_SOULS,AF285_DEFS,af332Summon,af285PoseOf,wire(){'+ability+'return {abilityFx,af285Fx:af285NetFx()};},draw(){let now=elapsed+.12;for(const f of af327S.fx){const age=now-f.t0,k=f.kind,px=42,col=f.color;if(age>f.life||age<0)continue;'+legacy+'}}})',E);
 if(mode==='external'){API.af332Summon({team:side},skeleton,l,8,.49,.49,0,dir===1?.8:.2);}
 else if(mode==='m45'||mode==='full'||mode==='one'||mode==='skip'){
  const d=API.AF285_DEFS[M45],cast=d.plan(caster);
  a(cast);
  const P=API.af285PoseOf(caster);a.equal(Object.keys(P.pose).length,0);
  if(d.check(caster,cast))d.impact(caster,{...cast,lane:mode==='skip'?(l+1)%3:l});
 }else{
  const d=API.AF285_DEFS[M44];
  const soul={claimed:false,team:dir===1?'enemy':'ally',lane:l,x:lf+dir*.04,until:2};
  API.AF285_SOULS.push(soul);
  const cast=d.plan(caster);a(cast);
  if(mode==='expired')E.elapsed=2.1;
  d.impact(caster,cast);
  a.equal(soul.claimed,mode!=='expired');
 }
 API.draw();a.equal(depth,0);a.equal(depthPeak,spells.length?1:0);
 const w=JSON.parse(JSON.stringify(API.wire()));a.deepEqual(w.abilityFx,[]);a(w.af285Fx.every(v=>v.k!=='blink'));a.equal(w.af285Fx.length,fx.length);
 const out={w,units:units.filter(v=>v.isSummon).map(v=>[v.x,v.lane,v.hp,v.atk,v.summonUntil,v.heroType,v.facingDir]),spells,heals,fx,stats,rings,rects};
 a.equal(rings.length,out.units.length);a.equal(rects.length,rings.length);
 return out;
}
let cases=0,wrong=0,unchanged=0,max=0,life8=0,life7=0;const rows=[];
for(const side of ['ally','enemy'])for(const l of [0,1,2])for(const W of [740,800])for(const low of [true,false])for(const x0 of [.055,.29,.46,.56,.72,.84,.945])for(const mode of ['m45','m44','heal','expired','full','one','skip','external']){
 const cfg={side,l,W,low,x0,mode},o=one(cfg,code),n=one(cfg,candidate);
 for(const k of ['units','heals','fx','stats','w'])a.equal(JSON.stringify(o[k]),JSON.stringify(n[k]));
 for(let i=0;i<o.spells.length;i++){
   const f=o.spells[i],g=n.spells[i],u=n.units[i];
   a.equal(JSON.stringify({...f,x0:g.x0}),JSON.stringify(g));a(n.rects[i][0]>=0&&n.rects[i][1]>=0&&n.rects[i][0]+n.rects[i][2]<=W&&n.rects[i][1]+n.rects[i][3]<=360);a.equal(n.rings[i][0],W*.08+W*.84*g.x0);
   const [rx,ry,rw,rh]=n.rings[i];
   a(rx-rw>=0&&ry-rh>=0&&rx+rw<=W&&ry+rh<=360);
   if(mode!=='external'){a.equal(g.x0,u[0]);a(g.x0>=.055&&g.x0<=.945);a.equal(u[4]-1.25,mode==='m44'?7:8);if(mode==='m44')life7++;else life8++;}
   if(f.x0!==g.x0){wrong++;max=Math.max(max,Math.abs(o.rings[i][0]-n.rings[i][0]));}
 }
 if(JSON.stringify(o)===JSON.stringify(n))unchanged++;
 else if(rows.length<8)rows.push({cfg,old:o.spells.map(f=>f.x0),birth:n.units.map(u=>u[0]),fixed:n.spells.map(f=>f.x0)});
 cases++;
}
console.log(JSON.stringify({base:sha(src),stockExtracted:sha(code),candidateExtracted:sha(candidate),cases,wrong,unchanged,max,life8,life7,wireSupport,rows,scope:'Mirrored side facing/control in source only. Actual spawn helper, effect emitter and Canvas blink branch, exact lane projection with fixture lane centers, scripted combat state. No browser, native, network, entire file writes or publication.'},null,2));
