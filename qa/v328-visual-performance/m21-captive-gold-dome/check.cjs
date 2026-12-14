const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto'),{createCanvas,loadImage}=require('@napi-rs/canvas');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex'),raw=fs.readFileSync(0),source=hash(raw);
a.equal(source,'154b0550d24ffc2ffe0b4aa7b02022aaeb5fe2649e276db8a990d24240d318cf');
const s=raw.toString(),id='af37_altin_muhafiz';
a(s.includes("function drawHero(u){\n  if(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed){u._vis=null;return;}"));
function cut(x,y){const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j);}
function fn(n){const p=s.indexOf('function '+n+'(');a(p>=0,n);let line=s.slice(p,s.indexOf('\n',p));return line.endsWith('}')?line:cut('function '+n+'(','\n}')+'\n}';}
const meta=JSON.parse(s.match(/var AF285_DOME_META=(\{[^}]+\})/)[1]),atlas=Buffer.from(s.match(/var AF285_DOME_SRC=\{blue:'data:image\/webp;base64,([^']+)/)[1],'base64');
const imageDecl=cut('var AF285_DOME_SRC=','var AF285_DOME_IMG=');
const gold=Buffer.from(imageDecl.match(/gold:'data:image\/webp;base64,([^']+)/)[1],'base64');
let code=['af285DomeOn','af327Shield','af327Incoming','af327DealDamage','af285Draw','af285Hittable','af285Foes','af285Effect','af285Emit','af285Pos','af285At','af285Dmg','af285Allies','af285Front','af285Begin','af285BeginCast','af285Impact','af285Retarget','af285ValidTarget','af285Pushable','af285PullStart','af285PullStep','af285Bite','afp177Release','afM58Hit','afM58Hold'].map(fn).join('\n')+
 '\n'+cut('const afM21GrantReceipt=','\n};')+'\n};\n'+cut('AF285_DEFS.afn_gece_yirticisi={','\n};')+'\n};\n'+cut('AF285_CUE.dome=','/* ---- Kalkan kubbesi');
const green=process.argv.includes('--green');
if(green)for(const change of require('./edit.cjs')){a.equal(code.split(change.old).length,2,change.old);code=code.replace(change.old,change.new);}
(async()=>{
 const img=await loadImage(gold),rows=[];
 for(const width of [740,800])for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const mode of ['absorbed','depleted','escape','replaced','ownerless']){
  const sg=team==='ally'?1:-1,op=sg===1?'enemy':'ally',eatId='afn_gece_yirticisi';
  const support={uid:1,heroType:id,team,lane,x:.5-sg*.14,hp:210,maxHp:250,atk:20};
  const t={uid:2,heroType:'af37_kilicli_asker',team,lane,x:.5,hp:45,maxHp:100};
  const v={uid:3,heroType:'af37_kilicli_asker',team,lane,x:.5-sg*.006,hp:95,maxHp:100};
  const enemy={uid:4,heroType:eatId,team:op,lane,x:.5+sg*.088,hp:150,maxHp:150,atk:20};
  const C=createCanvas(width,360),ctx=C.getContext('2d'),g=ctx.drawImage.bind(ctx),list=[],text=[];
  ctx.drawImage=(im,x,y,sw,sh,dx,dy,dw,dh)=>{list.push({frame:x/sw+4*y/sh,alpha:ctx.globalAlpha,x:dx+dw/2});g(im,x,y,sw,sh,dx,dy,dw,dh);};
  const f=()=>false,z=()=>0,nop=()=>{},D=(a,t,d)=>d;
  const E={ctx,window:{},AF285_DEFS:{},AF285_VFX:{},AF285_CUE:{},AF285_DOME_META:meta,af285DomeImg:()=>img,
   units:[support,t,v,enemy],elapsed:1,H:360,W:width,afp179IsBuried:f,af264Buried:f,af327Pas:()=>null,af287Answer:f,
   af285Fx:[],af285FxSeq:0,af310RamLabelOwners:new WeakMap(),LOW_POWER_DEVICE:false,af285Busy:f,afBulkDrawProps:nop,AF285_WIND:1,AF285_CAST:2,AF285_REC:3,AF310_EARTH:'earth',AF310_CLOUD:'cloud',afBulkFx4Draws:[],
   af310DenseCaptionRects:[],af310DenseCaptionPins:new WeakSet,af310RamCaptionRects:[],af310BoneCaptionRects:[],af310ShadowCaptions:[],af310ShadowBadges:[],af310CloudBurst:f,
   laneX:x=>width*(.08+.84*x),laneY:l=>110+l*65,af320PxFor:()=>58,afV310ArmorReceipts:new WeakMap(),af267Run:(k,t,u,d)=>d,af290Unit:()=>({armor:0}),af327AuraFrom:z,
   af264Targetable:u=>u.hp>0&&!u._afp177CaptiveBy,af264Hidden:f,af264Pierce:z,af264Armor:z,af285CounterDamage:D,af285CoverDamage:D,af285FrostDamage:D,af264IceHit:D,af323IsShooter:f,
   af263MarkDefense:nop,af327Text:(t,m)=>text.push(m),af264CombatEvent:nop,af263MarkCombatReaction:nop,af291Effect:nop,af291EffectSource:null,af285Stat:nop,AF285_COLORS:['#fff'],matchStats:{damage:0,unitDamage:{}},af327Glow:nop,
   AF285_PULLS:[],afM58Kind:eatId,afM58Bites:[],afM58Captive:new WeakMap(),afM52Walls:new WeakMap(),
   af327HealUnit:(o,k)=>{o.hp=Math.min(o.maxHp,o.hp+k);},af285Dir:u=>u.team==='ally'?1:-1,af291Observe:(u,k)=>k(),af330Uid:u=>u.uid,
   af285Ease:t=>t<.5?2*t*t:1-(-2*t+2)**2/2,af285Def:u=>E.AF285_DEFS[u.heroType],af285Cancel:nop,af285Free:()=>true,af285LibEmit:nop,af222Ok:f,unitAttackRange:()=>.07,burst:nop,
   af285Phase:(u,phase,dur)=>{u._af285S=phase;u._af285A=E.elapsed;u._af285B=E.elapsed+dur;}};
  vm.createContext(E);vm.runInContext(code,E);
  function activate(u){const d=E.AF285_DEFS[u.heroType],p=d.plan(u);a.equal(p.t,t);E.af285Begin(u,d,p);E.elapsed=u._af285B;E.af285BeginCast(u,d);const c=u._af285C;E.elapsed=c.hitAt;E.af285Impact(u,d,c);E.af285Phase(u,3,d.rec);return c;}
  activate(support);
  a.equal(t.absorb,20);a.equal(v.absorb,10);a.equal(t._af285DomeC,v._af285DomeC);a.equal(t.hp,50);
  if(mode==='depleted')a.equal(E.af327DealDamage(t,12,{team:op,kind:'hit',source:enemy}),0);
  const c=activate(enemy);a(c.data.jawStarted);a.equal(E.AF285_PULLS.length,1);
  if(mode==='escape'){t.lane=(lane+1)%3;t.x=.5+sg*.36;}
  E.elapsed=E.AF285_PULLS[0].end+.001;E.af285PullStep();a.equal(E.AF285_PULLS.length,0);
  a.equal(!!t._afp177CaptiveBy,mode!=='escape');
  a.equal(t.absorb,mode==='escape'?20:mode==='depleted'?0:7.6);
  a.equal(t.hp,mode==='depleted'?46:50);a.equal(v.absorb,10);
  function draw(exclude){const all=E.units;if(exclude)E.units=all.filter(u=>u!==t);ctx.clearRect(0,0,width,360);list.length=0;E.af285Draw();const p=ctx.getImageData(width/2-100,0,200,360).data;E.units=all;return {draws:[...list],painted:p.filter((x,i)=>i%4===3&&x>0).length,hash:hash(p)};}
  if(mode==='replaced')E.af327Shield(t,60,5);
  if(mode==='ownerless'){const i=E.units.indexOf(t);E.units[i]={...t};}
  const hidden=green&&['absorbed','depleted'].includes(mode);
  const subject=E.units.find(u=>u.uid===2),all=E.units;
  function onlyNeighbor(){if(subject===t)return draw(true);E.units=all.filter(u=>u!==subject);const o=draw(false);E.units=all;return o;}
  const held=draw(false),isolatedOther=onlyNeighbor();a.equal(held.draws.length,hidden?1:2);a.equal(isolatedOther.draws.length,1);
  if(mode==='depleted'){a.equal(t._af285DomeB,E.elapsed);if(!green)a.equal(held.draws[0].frame,12);}
  const otherPenalty=isolatedOther.draws[0].alpha-held.draws.at(-1).alpha;
  if(mode!=='escape'){
   if(hidden){a.equal(otherPenalty,0);a.equal(held.hash,isolatedOther.hash);}
   else {a(otherPenalty>.16);a(held.painted>isolatedOther.painted);}
   if(mode==='ownerless')E.units[all.indexOf(subject)]=t;
   a(E.afp177Release(enemy));E.elapsed+=.05;
  }else a.equal(otherPenalty,0);
  const after=draw(false);a.equal(after.draws.length,2);
  if(mode==='depleted')a.equal(after.draws[0].frame,12);
  if(mode==='depleted'){E.elapsed=t._af285DomeB+.421;const expired=draw(false);a.equal(expired.draws.length,1);a.equal(t._af285Dome,0);}
  rows.push({width,team,lane,mode,green,captive:mode!=='escape',hidden,held,isolatedOther,otherPenalty,after,absorb:t.absorb,hp:t.hp});
 }
 console.log(JSON.stringify({source,asset:hash(gold),tests:rows.length,scope:'Exact legal controlled plan/cast/pull/bite/dome path and Skia RGBA; adjacent unrelated systems stubbed; not natural full match or phone.',rows},null,2));
})().catch(e=>{console.error(e);process.exitCode=1});
