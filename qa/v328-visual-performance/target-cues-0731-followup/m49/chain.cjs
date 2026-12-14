'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const S=raw.toString('utf8'), id='afn_firtina_baglayici';
function cut(x,y){const i=S.indexOf(x),j=S.indexOf(y,i+x.length);a(i>=0&&j>i,x);return S.slice(i,j);}
const path=cut('AF285_VFX.chain_hop=function(f,p){','\n};')+'\n};';
const candidate=path.replace('  const A=af285At(f.lane,f.x0),B=af285At(f.lane,f.x1),M=AF285_CHAIN_META;',`  const w=f.card===afM49Kind?afM49FX.get(f):null;
  const A=af285At(f.lane,f.x0),B=af285At(f.lane,w?.confirmed?(w.x??f.x1):f.x1),M=AF285_CHAIN_META;`);
a.notEqual(candidate,path);
const reset=cut('function af285ResetBattleEffects(){','function af285Step(');
a(reset.includes('AF285_LATER.length=0;'));a(reset.includes('afM49Roots=new WeakMap();'));
const ageGate=cut('function af285Step(dt){','function af285PoseOf(u)');
a(ageGate.includes('if(f.t0+f.life<elapsed-.05)af285Fx.splice(i,1);'));
const exact=[
 ['function af285Dir(u)','function af285Allies(u,'],
 ['function af264Hidden(u)','function af264Victims('],
 ['function af264Root(u','function af264Area('],
 ['function af285Dmg(u','function af285Stun('],
 ['function af327DealDamage(tgt','function af264HealAmount('],
 ['function af285Emit(k','function af285NetFx('],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['function af285Later(delay,fn)','let af291EffectSource'],
 ['function af285LibEmit(u','const afM53PostImpactOwners'],
 ['const afM49Kind=','// V310 M50 sample'],
 ['AF285_DEFS.afn_firtina_baglayici={','{ // eski AF264 zincir']
].map(x=>cut(...x)).join('\n');
const flush=cut('  for(let i=0;i<AF285_LATER.length;){','  const scan=');
const prune=ageGate.slice(ageGate.indexOf('  for(let i=af285Fx.length-1;'),ageGate.indexOf('  if(!playing'));
function run(V,P){
 const {side,lane,width,opt,atlas,boss}=P,d=side==='ally'?1:-1,foe=side==='ally'?'enemy':'ally';
 const x=v=>side==='ally'?v:1-v;
 const mk=(uid,team,p,hp,l=lane)=>({uid,team,x:x(p),hp,maxHp:200,lane:l,heroType:'fixture'});
 const u={...mk(1,side,.30,100),heroType:id,atk:100},decoy=mk(2,side,.41,100);
 const foes=[mk(3,foe,.44,opt==='first-lethal'?60:190),mk(4,foe,.482,190),mk(5,foe,.523,190),mk(6,foe,.556,190)];
 if(boss)foes[0].isBoss=true;
 const cross=mk(7,foe,.441,100,(lane+1)%3);
 const units=[decoy,u,cross,...foes,...Array.from({length:14},(_,i)=>mk(10+i,i%2?side:foe,.16+i*.008,90,(lane+2)%3))];
 const dmg=[],root=[],draw=[],text=[],errors=[];let save=0;
 const ctx={globalAlpha:1,save(){save++;},restore(){save--;},translate(...v){draw.push(['translate',...v]);},scale(...v){draw.push(['scale',...v]);},
 drawImage(im,...q){draw.push(['atlas',...q]);},beginPath(){},moveTo(){},lineTo(){},closePath(){},fill(){draw.push(['polygon']);}};
 const M={fw:160,fh:160,left:.12,right:.91,ground:.73}, cImage={};
 const E={ctx,units,H:360,M49_WRISTS:[],AF285_DEFS:{},AF285_VFX:{},AF264:{assassin:'stealth',earth:'earth'},af285Fx:[],af285FxSeq:0,
 AF285_LATER:[],af291EffectSource:null,AF285_LIBKEYS:['fx_storm_bind'],af310RamLabelOwners:new WeakMap(),elapsed:1,LOW_POWER_DEVICE:false,
 af264Type:u=>u.heroType,afp179IsBuried:u=>!!u._buried,af285Stat(){},af291Effect(){},af291Observe:(u,fn)=>fn(),
 af264Ready:(u,k,time)=>{if((u[k]||0)>E.elapsed)return false;u[k]=E.elapsed+time;return true;},
 af264Fx:(kind,v,life)=>root.push([kind,v.uid,v.lane,v.x,E.elapsed,life]),unitAttackRange:()=>.26,
 laneX:t=>width*t,laneY:(l,t)=>140+l*52+t/80,af320PxFor:()=>40,af285Lite:()=>false,
 af285ChainImg:()=>atlas?cImage:null,AF285_CHAIN_META:M,af327Zig:(...v)=>draw.push(['zig',...v]),
 matchStats:{damage:0,allyDamageTaken:0,unitDamage:{}},af327Incoming:(u,t,n)=>n,
 afpGuildTrackDamage(){},af264CombatEvent:(k,t,src,n)=>dmg.push([t.uid,n,t.lane,t.x,E.elapsed]),af263MarkCombatReaction(){},
 af327Text:(t,txt)=>text.push([t.uid,txt]),console:{warn:(...x)=>errors.push(x)}};
 const api=vm.runInNewContext(exact+'\n'+(V?candidate:path)+`
 ({def:AF285_DEFS.afn_firtina_baglayici,afx:AF285_VFX.chain_hop,afM49FX,afM49RootDraw,af285At,
 tick(){${flush}},prune(){${prune}}, reset(){AF285_LATER.length=0;afM49Roots=new WeakMap();}})`,E);
 const plan=api.def.plan(u);a.equal(plan.t,foes[0]);const c={...plan,lane};
 api.def.onCast(u,c);
 const opening=E.af285Fx[0];a.equal(opening.x1,foes[0].x);a.equal(opening.life,.42);
 const snapshots=[];
 function trace(f,stage,t=E.elapsed){
   const time=E.elapsed;E.elapsed=t;draw.length=0;
   const p=Math.max(0,Math.min(.99999,(t-f.t0)/f.life));api.afx(f,p);
   const w=api.afM49FX.get(f);
   snapshots.push({stage,confirmed:!!w?.confirmed,damage:w?.d??0,root:w?.root??false,planned:f.x1,actual:w?.x,render:draw.slice()});
   if(w?.confirmed&&(w.d>0||w.root)){
     const end=V?w.x:f.x1, B=draw.find(x=>x[0]===(atlas?'translate':'zig'));a(B);
     if(atlas){const start=api.af285At(f.lane,f.x0),stop=api.af285At(f.lane,end);a(Math.abs(B[2]-(start.y+stop.y)/2-2)<1e-8);}
     else a.equal(B[3],end*width);
   }
   draw.length=0;E.elapsed=time;
 }
 trace(opening,'preview',1.03);
 if(opt==='first-move')foes[0].x+=d*.026;
 if(opt==='first-lane-hop')foes[0].lane=(lane+1)%3;
 if(opt==='first-kill')foes[0].hp=0;
 E.elapsed=1.16;api.def.impact(u,c);
 const receipts=[...dmg];a.equal(receipts.length,1);
 a.equal(receipts[0][0],['first-kill','first-lane-hop'].includes(opt)?4:3);
 trace(opening,'opening-after');
 const next=E.af285Fx.find(f=>api.afM49FX.get(f)?.index===1);
 a(next);
 const moving=foes.find(v=>v.x===next.x1&&v.hp>0);a(moving);
 if(opt==='next-move')moving.x+=d*.025;
 if(opt==='next-lane-hop')moving.lane=(lane+1)%3;
 if(opt==='next-out-of-limit')moving.x+=d*.16;
 if(opt==='scene-reset')api.reset();
 E.elapsed=1.301;api.tick();trace(next,'second-after');
 if(['next-lane-hop','next-out-of-limit','scene-reset'].includes(opt))a.equal(dmg.length,1);
 else a.equal(dmg.length,2);
 E.elapsed=1.443;api.tick();
 E.elapsed=1.585;api.tick();
 a(dmg.length<=4);a.equal(new Set(dmg.map(q=>q[0])).size,dmg.length);
 a.equal(decoy.hp,100);a.equal(cross.hp,100);
 a.equal(errors.length,0);
 a.deepEqual(dmg.map(q=>q[1]),[130,90,60,40].slice(0,dmg.length).map((d,i)=>opt==='first-lethal'&&i===0?60:d));
 const r0=root[0];a(r0);const owner=units.find(v=>v.uid===r0[1]);
 a.equal(owner._af264RootUntil,r0[4]+(owner.isBoss?.27:.6));
 const deadline=owner._af264RootUntil;
 const rootAt=t=>{E.elapsed=t;return JSON.parse(JSON.stringify(api.afM49RootDraw()));};
 const rootBefore=rootAt(deadline-.001);
 if(opt==='scene-reset')a.equal(rootBefore.length,0);else a.deepEqual(rootBefore,[['root',owner.uid,deadline]]);
 a.equal(rootAt(deadline).length,0);
 E.elapsed=3;api.prune();a.equal(E.af285Fx.length,0);
 a.equal(save,0);
 return {snapshots,dmg,root,text,rootBefore};
}
let count=0,diff=0,preserve=0,voidSecond=0;
const opts=['stationary','first-move','first-lane-hop','first-kill','next-move','next-lane-hop','next-out-of-limit','scene-reset','first-lethal'];
for(const side of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const opt of opts)for(const atlas of [false,true])for(const boss of [false,true]){
 const P={side,lane,width,opt,atlas,boss};
 const r=run(false,P),p=run(true,P);
 for(const k of ['dmg','root','text','rootBefore'])a.deepEqual(r[k],p[k]);
 for(let i=0;i<r.snapshots.length;i++){
  const X=r.snapshots[i],Y=p.snapshots[i];a.deepEqual({...X,render:null},{...Y,render:null});
  const changed=JSON.stringify(X.render)!==JSON.stringify(Y.render);
  if(X.confirmed&&(X.damage>0||X.root)&&X.actual!==X.planned){a(changed);diff++;}else {a(!changed);preserve++;}
  if(X.stage==='second-after'&&!X.confirmed)voidSecond++;
 }
 count++;
}
console.log(JSON.stringify({count,wrongEndpointConfirmed:diff,unchangedVisualControls:preserve,voidSecond,base:sha(raw),originalVisual:sha(path),candidateVisual:sha(candidate),
 scope:'Exact JS defs, hit dispatch and renderer command argument differential; no actual Canvas raster/game/network, immune/armor incoming mocked as straight 1x, manual boundary clocks. Chain asset image presence mocked. Source net untouched.'},null,2));
