const fs=require('fs'),crypto=require('crypto'),a=require('assert/strict');
const raw=fs.readFileSync(0),h=b=>crypto.createHash('sha256').update(b).digest('hex'),s=raw.toString();
a.equal(h(raw),'428a859faf92c3f42215a08f39f65d92d642e643381e201e518c2542981aa171');
const fn=k=>{const i=s.indexOf(k),j=s.indexOf('\n}',i);a(i>=0&&j>i);return s.slice(i,j+2)};
const hit=fn('function af323ApplyHit'),incoming=fn('function af327Incoming'),draw=fn('function afA14Draw');
const flow=fn('function af290BasicReady')+'\n'+fn('function af290CancelBasic');
const OLD="  {const af327d=af327Incoming(u,target,damage,'hit');if(af327d<0)return;damage=af327d>0?Math.max(1,Math.round(af327d)):0;}";
const NEW="  {const a14Absorb=u.heroType==='af37_iskelet_kalkanli'?(target.absorb||0):0;const af327d=af327Incoming(u,target,damage,'hit');if(af327d<0)return;damage=af327d>0?Math.max(1,Math.round(af327d)):0;if(!damage&&a14Absorb>0&&a14Absorb>(target.absorb||0))u._afA14ContactAt=elapsed;}";
a.equal(s.split(OLD).length,2);a(hit.includes(OLD));
const boxes=JSON.parse(s.match(/const afA14Bounds=(\[.*?\]),afA14State=/)[1]);
const make=new Function('w','hero','target','boxes','patched','audit','text',`
 const units=[hero,target],matchStats={damage:0,unitDamage:{}}, af378InLoop=false,af378Later=[];
 const noop=()=>{},falseFn=()=>false,id=(_a,_b,x)=>x,ctx={save:noop,restore:noop,translate:noop,scale:noop,drawImage:noop,globalAlpha:1};
 const afA14Sprite={complete:true,naturalWidth:1536},afA14State=new WeakMap(),afA14Bounds=boxes,window={__A14Audit:audit},afA1314ContextRepaint=false,af321Mode='2d',af321Ready=()=>({meta:{base:100,b:{y:0}}}),af321Scale=()=>1,afFL3=falseFn,af285PoseOf=()=>null;
 const card={delivery:'melee',wind:.22},af290Unit=u=>u===hero?card:null,af317QuietMinion=falseFn,af285CounterDamage=id,af285CoverDamage=id,af285FrostDamage=id;
 const afp179IsBuried=u=>!!u.buried,af264Buried=falseFn,af264Hidden=falseFn,af34033IsCloseCombat=()=>true,unitAttackRange=()=>.08,af320ChestY=()=>32,af323IsShooter=falseFn;
 const laneX=x=>w*(.08+.84*x),laneY=l=>110+68*l,af264Pierce=()=>0,af264Armor=()=>0,counterDamageMultiplier=()=>1,af327Pas=()=>null,af330Rand=()=>0;
 const af327Text=(o,v)=>text.push(v),af263MarkDefense=noop,af222Badge=noop,af287Answer=falseFn,af267Run=(_k,_t,_u,d)=>d,af327AuraFrom=()=>0,af264IceHit=id;
 const af222HitSound=noop,af264CombatEvent=noop,af327OnHit=noop,addCombatText=(_x,_y,t)=>text.push(t),AFX={hit:noop};
 const afpGuildTrackDamage=noop,af327HealUnit=noop;
 let elapsed=1;
 `+incoming+hit.replace(OLD,NEW)+'\n'+hit.replace('function af323ApplyHit','function af323ApplyStock')+'\n'+draw+'\n'+flow+`
 return {tick(t){elapsed=t;},ready:af290BasicReady,hit(u,v,d){return (patched?af323ApplyHit:af323ApplyStock)(u,v,d);},
 draw(u){afA14Draw(u,{kind:'M17'},null,laneX(u.x),laneY(u.lane),65,1);},stat:matchStats};
 `);
const rows=[];
for(const w of [740,800])for(const lane of [0,1,2])for(const d of [-1,1])for(const type of ['full','partial','bare','exact','immune','dodge','out-of-range','buried','other-full','fractional-full','fractional-spill','zero']){
 const rs=[];
 for(const patch of [false,true]){
  const u={heroType:type==='other-full'?'af37_iskelet_savasci':'af37_iskelet_kalkanli',x:.5,lane,team:d===1?'ally':'enemy',hp:138,attackPeriod:1.32,facingDir:d,cd:0};
  const v={x:.5+d*(type==='out-of-range'?.083:.045),lane,team:d===1?'enemy':'ally',hp:100,
    absorb:['bare','buried'].includes(type)?0:type==='partial'?6:type==='exact'?16:type==='fractional-spill'?15.2:24,absorbUntil:3};
  if(type==='immune')v.immuneUntil=3;
  if(type==='dodge'){v.dodgeUntil=3;v.dodgeBuff=1;}
  if(type==='buried')v.buried=true;
  const start=v.absorb,audit=new WeakMap(),text=[],g=make(w,u,v,boxes,patch,audit,text);
  g.tick(1);a.equal(g.ready(u,v),false);g.tick(1.15);g.draw(u);const wind=audit.get(u);
  a.equal(wind.key,'normal'); a([7,8].includes(wind.frame));
  g.tick(1.22);u.cd=0;a.equal(g.ready(u,v),true);g.hit(u,v,type.startsWith('fractional')?15.6:type==='zero'?0:16);g.draw(u);const contact=audit.get(u);
  const should=['bare','partial','fractional-spill'].includes(type)||patch&&['full','exact','fractional-full'].includes(type);
  a.equal(contact.key,should?'normal':'idle',[w,lane,d,type,patch]);
  if(should)a.equal(contact.frame,9);
  g.tick(1.37);g.draw(u);const rec=audit.get(u);if(should)a.equal(rec.frame,10);
  g.tick(1.56);g.draw(u);a.equal(audit.get(u).key,'idle');
  rs.push({wind:wind.frame,contact:contact.frame,contactKey:contact.key,rec:rec.frame,receipt:u._afA14ContactAt??null,hp:v.hp,absorb:v.absorb,spent:start-v.absorb,text,stat:g.stat});
 }
 a.deepEqual(rs.map(r=>[r.hp,r.absorb,r.text,r.stat])[0],rs.map(r=>[r.hp,r.absorb,r.text,r.stat])[1]);
 if(type==='full'||type==='exact')a(Math.abs(rs[0].spent-(type==='fractional-full'?15.6:16))<1e-9);
 rows.push({w,lane,d,type,stock:rs[0],candidate:rs[1]});
}
const p=raw.indexOf(Buffer.from(OLD)),n=Buffer.from(NEW);
const out=Buffer.concat([raw.subarray(0,p),n,raw.subarray(p+OLD.length)]);
a(Buffer.concat([out.subarray(0,p),Buffer.from(OLD),out.subarray(p+n.length)]).equals(raw));
console.log(JSON.stringify({base:h(raw),candidate:h(out),delta:n.length-OLD.length,edit:{old:OLD,new:NEW},rows,scope:'exact incoming/melee sink and M17 draw pose; mocked surrounding canvas/audio/events/card catalog; not device/live'},null,2));
