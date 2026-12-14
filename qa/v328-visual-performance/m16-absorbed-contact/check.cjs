const fs=require('fs'),a=require('node:assert/strict'),vm=require('vm'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const b=fs.readFileSync(0),source=sha(b);a.equal(source,'b3194a830b75adcec63711c798ef180892caf83aa3f2db382384efd8ed0b0245');
function cut(x,y,tail=''){const i=b.indexOf(x),j=b.indexOf(y,i+Buffer.byteLength(x));a(i>=0&&j>i,x);return b.subarray(i,j).toString()+tail;}
const id='af37_iskelet_savasci',m17='af37_iskelet_kalkanli';
const image=Buffer.from(cut('afA13Sprite.src="data:image/webp;base64,','"').split(',')[1],'base64');
const bounds=JSON.parse(cut('const afA13Bounds=',',afA13State').slice('const afA13Bounds='.length));
const fl=s=>s.match(/const afFL3E=[^\n]+\nfunction afFL3\([^\n]+/)[0];
const cutHero=cut('function drawHero(u){',"  if(u.heroType==='af37_tas_devi'",'}');
const art=fl(b.toString())+cut('function afA13Draw(u,R,C,x,y,px,k2){','\n}','\n}')+cutHero;
let logic=cut('function attack(u,target){','\n}','\n}')+cut('function af323ApplyHit(u,target,damage,ambush=false){','\n}','\n}')+
 cut('function af321MarkHit(u,target)','\n')+cut('function af327Incoming(att,tgt,dmg,kind){','function af327DealDamage(tgt,amount,o){');
logic+=cut('function af290BasicReady(u,target){','function af290Matchup');
const {old,new:next}=require('./edit.cjs');a.equal(logic.split(old).length,2);
const {createCanvas,loadImage}=require('@napi-rs/canvas');
(async()=>{
 const sheet=await loadImage(image),scenarios=[];
 for(const green of [false,true])for(const width of [740,800])for(const d of [1,-1])for(const lane of [0,1,2])for(const condition of ['full-absorb','leak','unshielded','immune','dodge','out-range','M17-control']){
  const type=condition==='M17-control'?m17:id;
  const u={heroType:type,team:d===1?'ally':'enemy',hp:100,maxHp:100,atk:20,x:.45,lane,cd:0,attackPeriod:.9,facingDir:d};
  const v={heroType:'af37_kilicli_asker',team:d===1?'enemy':'ally',hp:100,lane,x:.45+d*.04,absorb:condition==='leak'?5:condition==='unshielded'?0:20,absorbUntil:30};
  if(condition==='immune')v.immuneUntil=20;
  if(condition==='dodge'){v.dodgeUntil=20;v.dodgeBuff=1;}
  const C=createCanvas(width,360),ctx=C.getContext('2d'),noop=()=>{},f=()=>false,z=()=>0,I=(a,t,d)=>d;
  const E={afA1314ContextRepaint:false,gameMode:'duel',ctx,window:{__A13Audit:new WeakMap()},units:[u,v],elapsed:5,W:width,H:360,
   afA13Sprite:{complete:true,naturalWidth:sheet.width},afA13Bounds:bounds,afA13State:new WeakMap(),af321Mode:'2d',af321Ready:()=>({meta:{base:100,b:{y:0}}}),af321Scale:()=>.8,
   af320Resolve:()=>({kind:'fixture',cls:'fixture'}),AF320_CLASSES:{fixture:{h:10}},af320BodyPx:()=>48,af285PoseDX:()=>0,af310ArcherVisualDX:()=>0,af304LaneDY:()=>0,af34034MeleeFlankOffset:()=>0,af285PoseDY:()=>0,afp177DrawHero:f,afp179DrawHero:f,af285PoseOf:()=>null,af320Ease:()=>0,
   AF264:{assassin:'assassin',armor:'armor'},AF264_PASSIVES:{},AFX:{hit:noop},matchStats:{damage:0,unitDamage:{}},
   afp179IsBuried:f,af264Buried:f,af264Hidden:f,af290Unit:()=>({range:.08,wind:.12,delivery:'melee'}),af268Gun:()=>null,af34033IsCloseCombat:()=>true,unitAttackRange:()=>.08,afp177Devour:f,af222AttackSound:noop,af264CombatEvent:noop,af264Type:()=>type,af320ChestY:z,af323IsShooter:f,af327AttackMods:I,af334TryAreaPortalSplash:noop,af264Pierce:z,counterDamageMultiplier:()=>1,af222HitSound:noop,af327OnHit:noop,af317QuietMinion:f,addCombatText:noop,af327Text:(t,message)=>texts.push(message),af327Pas:()=>null,af267Run:(k,t,u,d)=>d,af327AuraFrom:z,af264Armor:z,af285CounterDamage:I,af285CoverDamage:I,af285FrostDamage:I,af264IceHit:I,af263MarkDefense:noop,af330Rand:z,af222Badge:noop,af378InLoop:false,laneY:l=>110+l*65,laneX:x=>width*x};
  let frames=[],texts=[];
  const g=ctx.drawImage.bind(ctx);ctx.drawImage=(img,x,y,...rest)=>{frames.push(y/256*4+x/256);g(img===E.afA13Sprite?sheet:img,x,y,...rest);};
  vm.createContext(E);vm.runInContext((green?logic.replace(old,next):logic)+art,E);
  function paint(t){E.elapsed=t;ctx.clearRect(0,0,width,360);frames=[];E.drawHero(u);a.equal(frames.length,1);const q=E.window.__A13Audit.get(u);return {key:q.key,frame:frames[0],facing:q.facing,hash:sha(ctx.getImageData(0,0,width,360).data)};}
  if(type===id)E.drawHero(u);
  a.equal(E.af290BasicReady(u,v),false);
  const hitAt=u._af290WindEnd,wind=type===id?paint(hitAt-.014):null;
  E.elapsed=hitAt;u.cd=0;a.equal(E.af290BasicReady(u,v),true);
  if(condition==='out-range')v.x=u.x+d*.3;
  E.attack(u,v);
  if(condition==='M17-control'){a.equal(u._afA14ContactAt,hitAt);a.equal(u._afA13ContactAt,undefined);scenarios.push({green,width,d,lane,condition,m17:true,hp:v.hp,absorb:v.absorb,texts});continue;}
  a.equal(wind.frame,9);a.equal(u._afHits??0,condition==='out-range'?0:1);
  const expected=condition==='unshielded'?80:condition==='leak'?85:100;
  a.equal(v.hp,expected);a.equal(v.hitFlash??0,v.hp<100?.13:0);
  const p=[paint(hitAt),paint(hitAt+.06),paint(hitAt+.142),paint(hitAt+.32),paint(hitAt+.331)];
  const contact=condition==='unshielded'||condition==='leak'||green&&condition==='full-absorb';
  if(contact){a.deepEqual(p.map(x=>x.frame).slice(0,4),[10,10,11,11]);a.equal(u._afA13ContactAt,hitAt);}
  else{a(p.every(x=>x.frame<4));a.equal(u._afA13ContactAt,undefined);}
  a(p[4].frame<4);a(p.every(x=>x.facing===d));
  scenarios.push({green,width,d,lane,condition,wind,p,hitAt,hp:v.hp,absorb:v.absorb,hitFlash:v.hitFlash??0,contact:u._afA13ContactAt??null,texts});
 }
 for(let j=0;j<scenarios.length/2;j++){
  const r=scenarios[j],g=scenarios[j+scenarios.length/2];
  for(const k of Object.keys(r))if(k!=='green'&&(r.condition!=='full-absorb'||!['p','contact'].includes(k)))a.deepEqual(r[k],g[k],k);
  if(r.condition==='full-absorb'){a.notEqual(r.p[0].hash,g.p[0].hash);a.deepEqual(r.p[4],g.p[4]);}
 }
 console.log(JSON.stringify({source,atlas:sha(image),testRows:scenarios.length,pairedCases:scenarios.length/2,scenarios},null,2));
})().catch(e=>{console.error(e);process.exitCode=1});
