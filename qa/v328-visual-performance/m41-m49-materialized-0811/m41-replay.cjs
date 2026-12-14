'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const root='';
const baseline='97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8',patched='54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8';
const orig="if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring)afM41RingBySheet.set(f,ring);}";
const edit="if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring){f.lane=ring.lane;f.x0=ring.x;afM41RingBySheet.set(f,ring);}}";
function load(file,hash){
 const b=fs.readFileSync(root+file);a.equal(sha(b),hash);
 const cut=(x,y)=>{const i=b.indexOf(x),j=b.indexOf(y,i+x.length);a(i>=0&&j>i,x);return b.subarray(i,j).toString('utf8');};
 const row=[
 ['var AF285_DEFS','function af285Def(u)'],
 ['function af285Emit(k,u,o){','/* ---- yetenek akışı'],
 ['function af285Impact(u,def,c){','function af285Cancel(u,def,why)'],
 ['function af285Later(delay,fn)','let af291EffectSource'],
 ['const afM41RingByCast','/* ---------- 3. ATEŞ ELEMENTALİ'],
 ['const AFP298_META =','function afp298Img('],
 ['function afp298Emit(u, c, when) {','/* Lav Golemi:'],
 ['  const I = af285Impact; af285Impact = function (u, def, c) { const was','\n})();']
 ].map(([x,y])=>cut(x,y));
 const reset=cut('function af285ResetBattleEffects(){','function af285Step(');
 const step=cut('  for(let i=0;i<AF285_LATER.length;){','  const scan=');
 const cleanup=cut('(function(){const n=function(){};for(const k of ["glow", "ring", "burst", "wave"','\n/* G06:');
 const receiver=cut('  applyOnlineSnapshot:function(snapshot,sequence){','\n  },')+'\n  }';
 const dispatcher=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
 const sender=cut('function af285NetFx(){','/* ---- yetenek akışı');
 a(b.includes('af285Fx:af285NetFx()'));
 return {code:row.join('\n'),reset,step,cleanup,receiver,dispatcher,sender,n:b.length};
}
const stock=load(process.argv[2],baseline),candidate=load(process.argv[3],patched);
const o49='w.confirmed=true;w.uid=v.uid;w.x=v.x;w.at=elapsed;w.d=d;w.root=root;';
a.equal(stock.code.replace(orig,edit).replace(o49,o49+'\n if(d>0||root)w.f.x1=v.x;'),candidate.code);
for(const k of ['reset','step','cleanup','receiver','dispatcher','sender'])a.equal(stock[k],candidate[k]);
a.equal(candidate.n-stock.n,57);
function context(T,width,id,authority){
 const draws=[],hits=[],burns=[],image={naturalWidth:256,naturalHeight:256};let now=[],depth=0;
 const ctx={globalAlpha:1,save(){depth++;},restore(){depth--;},translate(...z){now=z;},drawImage(im,...q){a.equal(im,image);draws.push({x:now[0],args:q});},beginPath(){},arc(){},fill(){}};
 const W={__AFPOnlineContext:{active:true,authority,matchId:id,lastAppliedSnapshot:0,modeId:'echo'}};
 const E={ctx,AF264:{poison:'af37_zehirci'},window:W,elapsed:0,units:[],gameMode:'echo',AF285_VFX:{},AF285_CUE:{},AF222_DRAW:{},LOW_POWER_DEVICE:false,
 af285Fx:[],af285FxSeq:0,AF285_LATER:[],af291EffectSource:null,afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),
 afp298Img:()=>image,af285At:(l,x)=>({x:x*width,y:140+l*50+x*width/80,px:38+l*5}),
 af285Hittable:u=>!!u&&u.hp>0,af285Dmg:(u,v,n)=>{hits.push([u.uid,v.uid,n,v.lane]);v.hp-=n;return n;},
 af285Burn:(u,v,d,t)=>burns.push([u.uid,v.uid,d,t]),af291Observe:(_u,f)=>f(),af285Stat(){},af327Glow(){},
 afM52Reset(){},af317PresentMinionDamage(){},fallenUnits:[],af323Shots:[],af327S:null,
 allySharedHP:430,allyTowerMax:430,allyLaneHP:[430,430,430],enemySharedHP:430,TOWER_MAX_HP:430,enemyLaneHP:[430,430,430],
 gold:2,energyCap:10,enemyEnergy:2,enemyEnergyCap:10,AF327_OT:0,MATCH_DURATION:180};
 for(const m of T.reset.matchAll(/(\w+)\.length=0/g))if(!(m[1] in E))E[m[1]]=[];
 const api=vm.runInNewContext(T.code+'\n'+T.cleanup+'\n'+T.reset+`\n({D:AF285_DEFS.af37_ates_buyucusu,af285Impact,af285ResetBattleEffects,af285NetFx,sheetMeta:AFP298_META,
 guest:${T.receiver.trim().slice('applyOnlineSnapshot:'.length)}, step(){${T.step}},draw(){${T.dispatcher}}})`,E);
 const read=(t=E.elapsed)=>{E.elapsed=t;draws.length=0;now=[];api.draw();a.equal(depth,0);return draws.map(x=>({...x}));};
 function snap(seq,matchId=W.__AFPOnlineContext.matchId){
  const list=E.units.map(({uid,team,heroType,x,lane,hp,maxHp})=>({uid,team,type:heroType,x,lane,hp,maxHp}));
  return JSON.parse(JSON.stringify({matchId,snapshotSeq:seq,elapsed:E.elapsed,units:list,af285Fx:api.af285NetFx(),
    allyPortalHp:[430,430,430],enemyPortalHp:[430,430,430],energy:2,energyCap:10,enemyEnergy:2,enemyEnergyCap:10}));
 }
 return {E,W,api,read,snap,hits,burns};
}
const fields=['a','b','card','id','k','lane','life','t0','team','x0','x1'];
const effects=s=>s.af285Fx.filter(f=>f.card==='af37_ates_buyucusu'&&f.k==='sheetfx'&&f.a===4);
const omit=({lane,x0,...rest})=>rest;
function newActors(H,P,scene){
 const {l0,l1,axis}=P;
 const u0={uid:1,heroType:'af37_ates_buyucusu',team:axis,lane:l0,x:.28,hp:100,maxHp:100,atk:60};
 const u1={uid:2,heroType:'af37_ates_buyucusu',team:P.opposed?(axis==='ally'?'enemy':'ally'):axis,lane:l1,x:.72,hp:100,maxHp:100,atk:75};
 const f=(u,uid,x)=>({uid,heroType:'fixture',team:u.team==='ally'?'enemy':'ally',lane:u.lane,x,hp:100,maxHp:100});
 const t0=f(u0,10,scene===1?.42:.37),t1=f(u1,11,scene===1?.61:.57);
 H.E.units=[u0,u1,t0,t1];
 const c0={t:t0,x:t0.x,lane:l0,data:{},done:false},c1={t:t1,x:t1.x,lane:l1,data:{},done:false};
 H.E.elapsed=1;H.api.D.onCast(u0,c0);
 H.E.elapsed=1.06;H.api.D.onCast(u1,c1);
 u0.lane=l1;u1.lane=l0;
 if(P.bothMove){t0.lane=l1;t0.x=.74;t1.lane=l0;t1.x=.29;}
 H.E.elapsed=1.39;H.api.af285Impact(u0,H.api.D,c0);
 H.E.elapsed=1.47;H.api.af285Impact(u1,H.api.D,c1);
 const spec=Array.from(H.E.af285Fx.filter(r=>r.k==='ember_ring'),({lane,x0})=>[lane,x0]);
 a.deepEqual(spec,[[l0,scene===1?.42:.37],[l1,scene===1?.61:.57]]);
 return {u0,u1,c0,c1,spec};
}
function expectedDraw(row,lane,px,meta,w,x){
 a.equal(row.x,x*w);
 const height=px*2,yy=140+lane*50+x*w/80;
 a(Math.abs(row.args[5]-(yy+px*.06-meta[4].bot*height))<1e-8);
 a.equal(row.args[6],height);a.equal(row.args[7],height);
}
function run(T,P){
 const {width}=P,H=context(T,width,'echo-A',true),G=context(T,width,'echo-A',false);
 const first=newActors(H,P,1),meta=H.api.sheetMeta;
 H.E.elapsed=2.34;H.api.step();
 const late=H.snap(7);
 a.equal(effects(late).length,2);
 for(const f of effects(late))a.deepEqual(Object.keys(f).sort(),fields);
 a.equal(G.api.guest(late),true);
 const mirrored=G.read();a.equal(mirrored.length,2);
 const local=H.read();a.equal(local.length,2);
 for(let i=0;i<2;i++){
   const [lane,x]=first.spec[i];
   expectedDraw(local[i],lane,38+lane*5,meta,width,x);
   if(T===candidate)expectedDraw(mirrored[i],lane,38+lane*5,meta,width,1-x);
 }
 // A genuine later packet can retain only the fresh second effect, not restart the expired first one.
 H.E.elapsed=2.415;const one=H.snap(8);a.equal(effects(one).length,1);
 a.equal(effects(one)[0].id,effects(late)[1].id);
 a.equal(G.api.guest(one),true);a.equal(G.read().length,1);
 a.equal(G.api.guest(late),false);a.equal(G.read().length,1);
 H.E.elapsed=2.50;const none=H.snap(9);a.equal(effects(none).length,0);
 a.equal(G.api.guest(none),true);a.equal(G.read().length,0);
 a.equal(G.api.guest(one),false);a.equal(G.read().length,0);
 // Reset cancels a genuinely queued third bomb, even if old packet/cast objects are still held.
 const third={t:first.c0.t,x:first.spec[0][1],lane:first.spec[0][0],data:{},done:false};
 H.E.elapsed=2.55;H.api.D.onCast(first.u0,third);H.api.af285Impact(first.u0,H.api.D,third);
 a.equal(H.E.AF285_LATER.length,1);
 const oldHits=H.hits.slice(),oldBurns=H.burns.slice();
 H.api.af285ResetBattleEffects();G.api.af285ResetBattleEffects();
 a.equal(H.E.af285Fx.length,0);a.equal(H.E.AF285_LATER.length,0);a.equal(G.E.af285Fx.length,0);
 H.E.elapsed=4;H.api.step();
 H.api.af285Impact(first.u0,H.api.D,first.c0);H.api.af285Impact(first.u1,H.api.D,first.c1);H.api.af285Impact(first.u0,H.api.D,third);
 a.equal(H.E.af285Fx.length,0);a.deepEqual(H.hits,oldHits);a.deepEqual(H.burns,oldBurns);
 H.W.__AFPOnlineContext.matchId='echo-B';G.W.__AFPOnlineContext.matchId='echo-B';
 G.W.__AFPOnlineContext.lastAppliedSnapshot=0;
 G.E.elapsed=0;
 a.equal(G.api.guest(late),false);a.equal(G.read().length,0);
 const second=newActors(H,P,2);
 H.E.elapsed=2.19;const fresh=H.snap(1);
 a.equal(G.api.guest(fresh),true);const restarted=G.read();a.equal(restarted.length,2);
 a.equal(G.api.guest(late),false);a.deepEqual(G.read(),restarted);
 a.equal(effects(fresh).some(f=>effects(late).some(g=>g.id===f.id)),false);
 for(let i=0;i<2;i++){
  const [lane,x]=second.spec[i];
  if(T===candidate)expectedDraw(restarted[i],lane,38+lane*5,meta,width,1-x);
 }
 H.E.elapsed=3;const ended=H.snap(2);a.equal(G.api.guest(ended),true);a.equal(G.read().length,0);
 return {late,one,none,fresh,ended,local,oldHits,oldBurns};
}
let cases=0,peerCorrect=0,expiredClosed=0,oldSceneRefused=0;
for(const width of [740,800])for(const l0 of [0,1,2])for(const l1 of [0,1,2])if(l0!==l1)for(const axis of ['ally','enemy'])for(const opposed of [false,true])for(const bothMove of [false,true]){
 const P={width,l0,l1,axis,opposed,bothMove},B=run(stock,P),C=run(candidate,P);
 a.deepEqual(B.local,C.local);a.deepEqual(B.oldHits,C.oldHits);a.deepEqual(B.oldBurns,C.oldBurns);
 for(const key of ['late','one','none','fresh','ended']){
  a.deepEqual({...B[key],af285Fx:null},{...C[key],af285Fx:null});
  a.equal(B[key].af285Fx.length,C[key].af285Fx.length);
  for(let i=0;i<B[key].af285Fx.length;i++){
   const x=B[key].af285Fx[i],y=C[key].af285Fx[i];
   if(x.k==='sheetfx'&&x.card==='af37_ates_buyucusu'&&x.a===4){a.deepEqual(omit(x),omit(y));peerCorrect++;}
   else a.deepEqual(x,y);
  }
 }
 cases++;expiredClosed++;oldSceneRefused++;
}
console.log(JSON.stringify({cases,peerCorrect,expiredClosed,oldSceneRefused,baseline,patched,
 scope:'Exact materialized files, full applyOnlineSnapshot receiver and FX dispatcher, actual reset/scheduled callback loop at scripted local clocks; synthetic authority snapshots and echo-mode lifecycle fixture only; no supported live Echo multiplayer claim, network, browser, or HTML output.'},null,2));
