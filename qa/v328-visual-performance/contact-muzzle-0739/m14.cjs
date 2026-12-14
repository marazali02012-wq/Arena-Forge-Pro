const fs=require('fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]);const h=x=>crypto.createHash('sha256').update(x).digest('hex');a.equal(h(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');const s=raw.toString(),id='af37_samuray';
const ids=JSON.parse(s.match(/const AF59_SELECTED_IDS=Object.freeze\((\[[^\n]+\])\)/)[1]);a.equal(ids.filter(k=>k===id).length,1);
function grab(first,last){const i=s.indexOf(first);a(i>=0&&s.indexOf(last,i)>i);return s.slice(i,s.indexOf(last,i));}
const draw=grab('function af285Draw(){','/* ---- ortak çizim parçaları');
const cleanup=s.match(/\(function\(\)\{const n=function\(\)\{\};for\(const k of \["glow",[^\n]+\n/)[0];
const decl='const afM53PostImpactOwners=new WeakMap();', newDecl=decl+'\nconst afM14CounterOwners=new WeakMap();';
const emit="  af285LibEmit(tgt,'fx_ice_slash',att.x,tgt.lane,.44,3,9,1.1);";
const newEmit="  const slash=af285LibEmit(tgt,'fx_ice_slash',att.x,tgt.lane,.44,3,9,1.1);\n  if(slash&&tgt.heroType==='af37_samuray')afM14CounterOwners.set(slash,att);";
const pos="  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):ground?c:(t?af285Pos(t):c);";
const newPos="  const counter=f.card==='af37_samuray'&&name==='fx_ice_slash'&&from===3&&to===9;\n  const attacker=counter?afM14CounterOwners.get(f):null;\n  const followCounter=attacker&&units.includes(attacker)&&attacker.hp>0&&attacker.team!==f.team&&attacker.lane===f.lane&&Math.abs(attacker.x-f.x0)<.012;\n"+pos.replace('pos=','pos=counter?(followCounter?af285Pos(attacker):c):');
const patches=[[decl,newDecl],[emit,newEmit],[pos,newPos]];
let changed=s;
for(const [x,y] of patches){a.equal(changed.split(x).length,2);changed=changed.replace(x,y);}
let inverse=changed;for(const [x,y] of patches.slice().reverse()) inverse=inverse.replace(y,x);a.equal(inverse,s);
const source=grab('AF285_DEFS.'+id+'={','AF285_DEFS.af37_savas_muhendisi=')+grab('function af285ValidTarget(u,v,range)','function af285BoneWall')+grab('function af285Dir(u)','function af285Allies')+grab('function af285LibEmit(u,name','/* ---- Buz şifası')+grab('function af285Emit(k,u,o)','function af285NetFx()')+grab('function af285Pos(u)','function af285Unit')+grab('function af285FxFrame(', '/* Genel kütüphane efekti');
const report=[];
for(const team of ['ally','enemy'])for(let lane=0;lane<3;lane++)for(const state of ['clean','ally-first','other-enemy-first','gone','lane-changed','expired','ranged','packet-copy']){
 const sign=team==='ally'?1:-1,opp=team==='ally'?'enemy':'ally',rows=[];
 for(const cand of [false,true]){
  const u={heroType:id,team,hp:100,atk:25,lane,x:.5,_vis:{x:380,y:200,px:50}};
  const x=.5+sign*.04,anchor=x*760;
  const t={team:opp,hp:100,lane,x,_vis:{x:anchor+sign*18,y:197,px:50},shooter:state==='ranged'};
  const decoy={team:state==='other-enemy-first'?opp:team,hp:100,lane,x:x+sign*.003,_vis:{x:anchor-sign*22,y:185,px:50}};
  const frames=[];let placement;const stack=[];
  const ctx={globalAlpha:1,save(){stack.push([this.globalAlpha,placement]);},restore(){[this.globalAlpha,placement]=stack.pop()},translate(x,y){placement={x,y}},scale(){},drawImage(){frames.push(placement)}};
  const c={window:{},AF285_DEFS:{},AF285_VFX:{ability_burst:()=>{throw Error('old effect should be suppressed')}},AF285_CUE:{},AF222_DRAW:{},AF285_LIBKEYS:['fx_ice_slash'],AF285_FXLIB:{fx_ice_slash:{meta:{cols:3,rows:4,fw:100,fh:100,center:.5,ground:.9}}},af285FxImg:()=>({}),AF285_CAST:2,AF285_WIND:1,ctx,elapsed:5,af285Fx:[],af285FxSeq:0,LOW_POWER_DEVICE:false,units:state==='clean'||state==='expired'||state==='ranged'?[u,t]:[decoy,u,t],
   af285Effect:(actor,key,x,life)=>c.af285Emit(key,actor,{x0:x,life}),af285CastDash:(actor,v)=>{actor.x+=sign*.015},af285Dmg:(actor,v,d)=>v.hp-=d,af323IsShooter:v=>v.shooter,af285Free:()=>true,unitAttackRange:()=>.08,af264Targetable:()=>true,af264Buried:()=>false,af264Hidden:()=>false,afp179IsBuried:()=>false,
   laneX:x=>x*760,laneY:()=>200,af320PxFor:()=>50,af310RamCaptionRects:[],af310BoneCaptionRects:[],af310ShadowCaptions:[],af310ShadowBadges:[],af310DenseCaptionRects:[],af310DenseCaptionPins:new WeakSet,af285Busy:()=>false,afBulkDrawProps(){},af310CloudBurst:()=>false,afBulkFx4Draws:[],AF310_CLOUD:'NONE',AF310_EARTH:'NONE2'};
  let code=source;if(cand)for(const [x,y] of patches)code=code.replace(x,y);
  vm.createContext(c);vm.runInContext(code+cleanup+draw,c);
  c.AF285_DEFS[id].impact(u);c.elapsed=state==='expired'?6.251:6.0;
  const out=c.af285CounterDamage(t,u,40,'hit');const fail=['expired','ranged'].includes(state);
  a.equal(out,fail?40:10);a.equal(t.hp,fail?100:79.5);
  if(!fail)a.equal(c.af285CounterDamage(t,u,40,'hit'),40);
  if(state==='gone')c.units=c.units.filter(v=>v!==t);
  if(state==='lane-changed')t.lane=(lane+1)%3;
  if(state==='packet-copy')c.af285Fx=c.af285Fx.map(f=>({...f}));
  c.af285Draw();a.equal(frames.length,fail?0:1);
  if(!fail){const chosen=cand?(['gone','lane-changed','packet-copy'].includes(state)?{x:anchor,y:202}:{x:t._vis.x,y:199}):state==='clean'?{x:t._vis.x,y:199}:{x:decoy._vis.x,y:187};
    a.deepEqual(frames[0],chosen);}
  rows.push({cand,x:frames[0]?.x??null,mechanics:{out,hp:t.hp,selfX:u.x,until:u._af285CounterUntil}});
 }
 a.deepEqual(rows[0].mechanics,rows[1].mechanics);report.push({team,lane,state,rows});
}
console.log(JSON.stringify({candidateSHA:h(changed),report}));
