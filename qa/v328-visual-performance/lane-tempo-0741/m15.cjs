const fs=require('fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]);const h=x=>crypto.createHash('sha256').update(x).digest('hex');a.equal(h(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');const s=raw.toString(),id='af37_ork_savasci';
function grab(first,last){const i=s.indexOf(first);a(i>=0&&s.indexOf(last,i)>i);return s.slice(i,s.indexOf(last,i));}
const ids=JSON.parse(s.match(/const AF59_SELECTED_IDS=Object.freeze\((\[[^\n]+\])\)/)[1]);a.equal(ids.filter(k=>k===id).length,1);
const atlas=s.match(/"unit\.atlas\.af37_ork_savasci":"data:image\/webp;base64,([A-Za-z0-9+/=]+)"/);
const old="x=b.x+(f.team==='ally'?1:-1)*px*.15;ctx.beginPath();",nu="x=b.x+(f.card==='af37_ork_savasci'&&f.x1!==f.x0?(f.x1>f.x0?1:-1):(f.team==='ally'?1:-1))*px*.15;ctx.beginPath();";
a.equal(s.split(old).length,2);const changed=s.replace(old,nu);a.equal(changed.replace(nu,old),s);
const draw=grab('function af285Draw(){','/* ---- ortak çizim parçaları');
const cleanup=s.match(/\(function\(\)\{const n=function\(\)\{\};for\(const k of \["glow",[^\n]+\n/)[0];
const def=grab('AF285_DEFS.'+id+'={','const afG06FrozenArrowVisual=');
const core=grab('function af285Advance(u,t,dist,space=null)','function af285Pushable')+grab('function af285ValidTarget(u,v,range)','function af285BoneWall')+grab('function af285Dir(u)','function af285Allies')+grab('function af285Emit(k,u,o)','function af285NetFx()')+grab('function af285At(lane,x)','function af285Unit');
const vfx=grab('AF285_VFX.shadow_dash=function(f,p){','/* ---------- 3. GECE BÜYÜCÜSÜ');
const rows=[];
for(const sign of [1,-1])for(const lane of [0,1,2])for(const mode of ['forward','behind-after-lock','blocked-at-gap','other-lane']){
 const rr=[];
 for(const cand of [false,true]){
  const team=sign===1?'ally':'enemy',u={heroType:id,team,hp:100,atk:20,x:.5,lane};
  const t={team:team==='ally'?'enemy':'ally',hp:100,x:.5+sign*.12,lane};
  const marks=[];let start;
  const ctx={save(){},restore(){},createLinearGradient(){return {addColorStop(){}}},beginPath(){},ellipse(){},fill(){},stroke(){},moveTo(x,y){start=x;},lineTo(x,y){marks.push((start+x)/2);}};
  const c={AF285_WIND:1,window:{},AF285_DEFS:{},AF285_VFX:{ability_burst(){throw Error('removed')},label(){}},AF285_CUE:{},AF222_DRAW:{},ctx,elapsed:5,af285Fx:[],af285FxSeq:0,af310RamLabelOwners:new WeakMap,LOW_POWER_DEVICE:false,units:[u,t],af264Targetable:v=>v.hp>0,af264Buried:()=>false,af264Hidden:()=>false,afp179IsBuried:()=>false,requiredUnitGap:()=>.03,
   af285Dmg:(u,v,d)=>v.hp-=d,af285Knock:(u,v,d)=>v.x+=sign*d,af285Effect:(u,k,x,life,a,b)=>c.af285Emit(k,u,{x0:x,life,a,b}),
   af310AlizeDash:()=>false,af310CloudDash:()=>false,laneX:x=>x*760,laneY:l=>110+l*65,af320PxFor:()=>72,
   af310RamCaptionRects:[],af310BoneCaptionRects:[],af310ShadowCaptions:[],af310ShadowBadges:[],af310DenseCaptionRects:[],af310DenseCaptionPins:new WeakSet,af285Busy:()=>false,afBulkDrawProps(){},af310CloudBurst:()=>false,afBulkFx4Draws:[],AF310_CLOUD:'NONE',AF310_EARTH:'NONE2'};
  vm.createContext(c);vm.runInContext(def+core+(cand?vfx.replace(old,nu):vfx)+cleanup+draw,c);
  const d=c.AF285_DEFS[id],p=d.plan(u);
  if(mode==='behind-after-lock')t.x=.5-sign*.09;
  if(mode==='blocked-at-gap')t.x=.5+sign*.01;
  if(mode==='other-lane')t.lane=(lane+1)%3;
  a.equal(p.t,t);d.impact(u,{t:p.t});c.elapsed=5.08;c.af285Draw();
  const f=c.af285Fx.find(z=>z.k==='shadow_dash');
  if(mode==='blocked-at-gap'||mode==='other-lane'){a.equal(f,undefined);a.equal(marks.length,0);}
  else {a(f);a.equal(marks.length,3);const direction=cand?Math.sign(f.x1-f.x0):sign;a(marks.every(v=>Math.abs(v-(f.x1*760+direction*72*.15))<1e-8));}
  rr.push({cand,mark:marks[0]??null,mechanics:{owner:u.x,victim:t.x,hp:t.hp,dash:f?[f.x0,f.x1]:null}});
 }
 a.deepEqual(rr[0].mechanics,rr[1].mechanics);rows.push({sign,lane,mode,rr});
}
console.log(JSON.stringify({atlasSHA:h(Buffer.from(atlas[1],'base64')),candidateSHA:h(changed),rows}));
