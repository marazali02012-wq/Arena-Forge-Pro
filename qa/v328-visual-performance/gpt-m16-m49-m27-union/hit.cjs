'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=b=>require('crypto').createHash('sha256').update(b).digest('hex');
const raw=process.argv.slice(2).map(p=>fs.readFileSync(p));a.deepEqual(raw.map(sha),['fe3676c0e82d28c075e8d2c041365353c3c2334e3a5c0def75b9e6cdd380519f','cf1fcd0d0623078b26b55b88be6a8a02b296aad0debcd92d31f967070044f944']);
const src=raw.map(b=>b.toString());
const memo=new Map(); const cut=(s,x,y)=>{const k=src.indexOf(s)+'|'+x+'|'+y;if(memo.has(k))return memo.get(k);let i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);const v=s.slice(i,j);memo.set(k,v);return v}; const boxes=src.map(s=>JSON.parse(s.match(/const afA13Bounds=(\[.*?\]),afA13State=/)[1]));const owners=src.map(s=>s.includes('afM47VineSproutOwners.set(f,{caster:u,cast:c})'));
const fn=(s,n)=>cut(s,'function '+n+'(','\n}')+'\n}';
const no=()=>{},falseFn=()=>false,id=(_a,_b,x)=>x;
const clone=x=>JSON.parse(JSON.stringify(x));
function hitTrial(s,w,l,d,mode){
 const u={heroType:mode==='other'?'af37_iskelet_kalkanli':'af37_iskelet_savasci',x:.5,lane:l,team:d===1?'ally':'enemy',hp:138,attackPeriod:1.32,facingDir:d,cd:0};
 const v={x:.5+d*(mode==='range'?.083:.045),lane:l,team:d===1?'enemy':'ally',hp:100,absorb:mode==='bare'?0:mode==='partial'?6:mode==='exact'?16:24,absorbUntil:3};
 if(mode==='immune')v.immuneUntil=3;if(mode==='dodge'){v.dodgeUntil=3;v.dodgeBuff=1;}if(mode==='buried')v.buried=true;
 let info,events={},text=[],draws=[];const ctx={save:no,restore:no,translate:no,scale:no,drawImage(...x){draws.push(x.slice(1))},setTransform:no,globalAlpha:1};
 const E={units:[u,v],elapsed:1,matchStats:{damage:0,unitDamage:{}},af378InLoop:false,af378Later:[],ctx,canvas:{addEventListener(n,f){events[n]=f}},DPR:1,playing:true,window:{__AFPBattleSceneFrameReady:true,__A13Audit:{set:(_u,r)=>info=r}},afA13Sprite:{complete:true,naturalWidth:1536},afA13State:new WeakMap(),afA13Bounds:boxes[src.indexOf(s)],af321Mode:'2d',af321Ready:()=>({meta:{base:100,b:{y:0}}}),af321Scale:()=>1,afFL3:falseFn,af285PoseOf:()=>null,af321Heals:[],AF285_WIND:1,AF285_CAST:2,
 af290Unit:x=>x===u?{delivery:'melee',wind:.22}:null,af317QuietMinion:falseFn,af285CounterDamage:id,af285CoverDamage:id,af285FrostDamage:id,afp179IsBuried:x=>!!x.buried,af264Buried:falseFn,af264Hidden:falseFn,af34033IsCloseCombat:()=>true,unitAttackRange:()=>.08,af320ChestY:()=>32,af323IsShooter:falseFn,laneX:x=>w*(.08+.84*x),laneY:l=>110+68*l,af264Pierce:()=>0,af264Armor:()=>0,counterDamageMultiplier:()=>1,af327Pas:()=>null,af330Rand:()=>0,af327Text:(_o,v)=>text.push(v),af263MarkDefense:no,af222Badge:no,af287Answer:falseFn,af267Run:(_k,_t,_u,d)=>d,af327AuraFrom:()=>0,af264IceHit:id,af222HitSound:no,af264CombatEvent:no,af327OnHit:no,addCombatText:(_x,_y,t)=>text.push(t),AFX:{hit:no},afpGuildTrackDamage:no,af327HealUnit:no};
 const render=()=>{draws=[];E.afA13Draw(u,{kind:'M16'},null,E.laneX(u.x),E.laneY(u.lane),65,1);return clone({key:info.key,frame:info.frame,draws});};E.draw=()=>render();
 vm.createContext(E);vm.runInContext([fn(s,'af327Incoming'),fn(s,'af323ApplyHit'),fn(s,'afA13Draw'),fn(s,'af290BasicReady'),fn(s,'af290CancelBasic'),cut(s,'let battlefieldCacheCanvas=null','/* v3.19 FULL VISUAL REBUILD')].join('\n'),E);
 a.equal(E.af290BasicReady(u,v),false);E.elapsed=1.15;const wind=render();E.elapsed=1.22;u.cd=0;a.equal(E.af290BasicReady(u,v),true);E.af323ApplyHit(u,v,mode==='zero'?0:mode==='fractional'?15.6:16);const contact=render();events.contextrestored();const restore=clone({key:info.key,frame:info.frame,draws});a.deepEqual(contact,restore);E.elapsed=1.37;const rec=render();events.contextrestored();a.equal(info.frame,rec.frame);E.elapsed=1.56;const idle=render();a.equal(idle.key,'idle');return {wind,contact,rec,idle,mechanics:{hp:v.hp,absorb:v.absorb,text,stat:E.matchStats}};
}
let hit=0,hitFixed=0;
for(const w of [740,800])for(const l of [0,1,2])for(const d of [-1,1])for(const m of ['full','exact','partial','bare','immune','dodge','buried','range','other','fractional','zero']){const [o,n]=src.slice(0,2).map(s=>hitTrial(s,w,l,d,m));a.deepEqual(o.mechanics,n.mechanics);a.deepEqual(o.wind,n.wind);a.deepEqual(o.idle,n.idle);if(['full','exact','fractional'].includes(m)){a.equal(o.contact.key,'idle');a.equal(n.contact.frame,10);a.equal(n.rec.frame,11);hitFixed++;}else a.deepEqual(o,n);hit++;}
console.log(JSON.stringify({hit,hitFixed}));
