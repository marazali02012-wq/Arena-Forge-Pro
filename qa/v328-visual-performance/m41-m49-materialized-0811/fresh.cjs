'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const root=process.argv[2];
const baseline='375607be52fe4f107eccdddfabe5d8e2e64d439f8d10175416cdf740e7290a21';
const orig='w.confirmed=true;w.uid=v.uid;w.x=v.x;w.at=elapsed;w.d=d;w.root=root;';
const edit=orig+'\n if(d>0||root)w.f.x1=v.x;';
function load(file,hash){
 const b=fs.readFileSync(root+file);a.equal(sha(b),hash);
 const cut=(x,y)=>{const i=b.indexOf(x),j=b.indexOf(y,i+x.length);a(i>=0&&j>i,x);return b.subarray(i,j).toString('utf8');};
 const row=[
 ['var AF285_DEFS','function af285Def(u)'],
 ['function af285Dir(u)','function af285Allies(u,'],
 ['function af264Hidden(u)','function af264Victims('],
 ['function af264Ready(u','function af264Root('],
 ['function af264Root(u','function af264Area('],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['function af285LibEmit(u','const afM53PostImpactOwners'],
 ['const M49_WRISTS=','// V310 M50 sample'],
 ['AF285_DEFS.afn_firtina_baglayici={','{ // eski AF264 zincir'],
 ['AF285_VFX.chain_hop=function(f,p){','/* ---------- 2. ATEŞ BÜYÜCÜSÜ'],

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
 const offset=b.indexOf(orig);a(offset>=0);a.equal(b.indexOf(orig,offset+1),-1);
 const digest=crypto.createHash('sha256').update(b.subarray(0,offset)).update(edit).update(b.subarray(offset+Buffer.byteLength(orig))).digest('hex');
 return {digest,code:row.join('\n'),reset,step,cleanup,receiver,dispatcher,sender,n:b.length};
}
const stock=load('v328-18-m41.html',baseline),candidate={...stock,code:stock.code.replace(orig,edit)};
a.notEqual(candidate.code,stock.code);a.equal(candidate.code.replace(edit,orig),stock.code);
function context(T,width,id,authority,atlas){
 const draws=[],hits=[],burns=[],roots=[],image={naturalWidth:256,naturalHeight:256},chain={isChain:true};let now=[],depth=0;
 const ctx={globalAlpha:1,save(){depth++;},restore(){depth--;},translate(...z){now=z;},scale(){},drawImage(im,...q){draws.push({kind:im===chain?'chain':'sheet4',x:now[0],y:now[1],args:q});},beginPath(){},arc(){},fill(){},moveTo(){},lineTo(){},closePath(){}};
 const W={__AFPOnlineContext:{active:true,authority,matchId:id,lastAppliedSnapshot:0,modeId:'echo'}};
 const E={ctx,H:360,AF285_WIND:1,AF285_CAST:2,af285Ease:t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,AF264:{poison:'af37_zehirci',assassin:'stealth',earth:'earth'},af264Type:u=>u.heroType,afp179IsBuried:u=>!!u.buried,af264Fx:(k,u)=>roots.push([k,u.uid,u.lane]),window:W,elapsed:0,units:[],gameMode:'echo',AF285_VFX:{},AF285_CUE:{},AF222_DRAW:{},LOW_POWER_DEVICE:false,
 af285Fx:[],af285FxSeq:0,AF285_LATER:[],af291EffectSource:null,afA09GlyphFX:new WeakMap(),AF285_LIBKEYS:['fx_storm_bind'],af310RamLabelOwners:new WeakMap(),
 afp298Img:()=>image,af285ChainImg:()=>atlas?chain:null,AF285_CHAIN_META:{left:.10,right:.9,ground:.78,fw:128,fh:128},
 af327Zig:(...q)=>draws.push({kind:'zig',args:q}),af285Lite:()=>false,unitAttackRange:()=>.27,laneX:x=>x*width,laneY:(l,x)=>140+l*50+x/80,af320PxFor:(_k,l)=>38+l*5,af285At:(l,x)=>({x:x*width,y:140+l*50+x*width/80,px:38+l*5}),
 unusedHittable:u=>!!u&&u.hp>0,af285Dmg:(u,v,n)=>{const d=v.absorb?0:Math.min(v.hp,n);hits.push([u.uid,v.uid,d,v.lane]);v.hp-=d;return d;},
 af285Burn:(u,v,d,t)=>burns.push([u.uid,v.uid,d,t]),af291Observe:(_u,f)=>f(),af285Stat(){},af327Glow(){},
 afM52Reset(){},af317PresentMinionDamage(){},fallenUnits:[],af323Shots:[],af327S:null,
 allySharedHP:430,allyTowerMax:430,allyLaneHP:[430,430,430],enemySharedHP:430,TOWER_MAX_HP:430,enemyLaneHP:[430,430,430],
 gold:2,energyCap:10,enemyEnergy:2,enemyEnergyCap:10,AF327_OT:0,MATCH_DURATION:180};
 for(const m of T.reset.matchAll(/(\w+)\.length=0/g))if(!(m[1] in E))E[m[1]]=[];
 const api=vm.runInNewContext(T.code+'\n'+T.cleanup+'\n'+T.reset+`\n({D:AF285_DEFS.af37_ates_buyucusu,K:AF285_DEFS.afn_firtina_baglayici, afM49FX, renderHop(f,p){AF285_VFX.chain_hop(f,p);},af285Impact,af285ResetBattleEffects,af285NetFx,sheetMeta:AFP298_META,
 guest:${T.receiver.trim().slice('applyOnlineSnapshot:'.length)}, step(){${T.step}},draw(){${T.dispatcher}}})`,E);
 const read=(t=E.elapsed)=>{E.elapsed=t;draws.length=0;now=[];api.draw();a.equal(depth,0);return draws.map(x=>({...x}));};
 function snap(seq,matchId=W.__AFPOnlineContext.matchId){
  const list=E.units.map(({uid,team,heroType,x,lane,hp,maxHp})=>({uid,team,type:heroType,x,lane,hp,maxHp}));
  return JSON.parse(JSON.stringify({matchId,snapshotSeq:seq,elapsed:E.elapsed,units:list,af285Fx:api.af285NetFx(),
    allyPortalHp:[430,430,430],enemyPortalHp:[430,430,430],energy:2,energyCap:10,enemyEnergy:2,enemyEnergyCap:10}));
 }
 const hop=(f,p)=>{draws.length=0;now=[];api.renderHop(f,p);return draws.map(v=>({...v}));};
 return {E,W,api,read,hop,snap,hits,burns,roots};
}
const chain=s=>s.af285Fx.filter(f=>f.card==='afn_firtina_baglayici'&&f.k==='chain_hop');
const ring=s=>s.af285Fx.filter(f=>f.card==='af37_ates_buyucusu'&&['sheetfx','ember_ring','fire_pillar'].includes(f.k));
function scene(H,P,seq){
 const {team,lane,mode}=P,d=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',X=x=>team==='ally'?x:1-x;
 const ln=(lane+1)%3;
 const src={uid:1,heroType:'afn_firtina_baglayici',team,lane,x:X(.3),hp:100,maxHp:100,atk:20};
 const fire={uid:7,heroType:'af37_ates_buyucusu',team,lane:ln,x:X(.32),hp:100,maxHp:100,atk:60};
 const mk=(uid,x,l=lane,hp=100)=>({uid,heroType:'fixture',team:foe,lane:l,x:X(x),hp,maxHp:100});
 const u0=mk(2,.435,lane,mode==='root-only'?10:100),u1=mk(3,.49),u2=mk(4,.53),ft=mk(8,.43,ln);
 if(mode==='root-only')u1.absorb=true;
 H.E.units=[src,u0,u1,u2,fire,ft];
 const plan=H.api.K.plan(src);a.equal(plan.t,u0);
 const C={...plan,lane,data:{},done:false},F={x:ft.x,t:ft,lane:ln,data:{},done:false};
 H.E.elapsed=1;H.api.K.onCast(src,C);H.api.D.onCast(fire,F);
 fire.lane=lane; // M41 sheet uses the already-corrected ground recipient channel, not current lane.
 H.E.elapsed=1.36;H.api.af285Impact(src,H.api.K,C);H.api.af285Impact(fire,H.api.D,F);
 let hops=H.E.af285Fx.filter(f=>f.k==='chain_hop');a.equal(hops.length,2);
 const second=hops[1],scheduled=H.E.AF285_LATER[0];a.equal(scheduled.t,1.5);
 H.E.elapsed=1.42;const before=H.snap(seq);a.equal(chain(before).find(f=>f.id===second.id)?.x1,X(.49));
 if(mode!=='stationary')u1.x+=d*.028;
 H.E.elapsed=1.501;H.api.step();
 const w=H.api.afM49FX.get(second);a(w.confirmed);a.equal(w.uid,u1.uid);a.equal(w.x,u1.x);
 if(mode==='root-only')a(w.root&&w.d===0);else a(w.d>0);
 a(H.E.AF285_LATER.some(q=>q.t>1.50&&q.t<1.65));
 a.equal(H.E.af285Fx.filter(f=>f.k==='chain_hop').length,3);
 H.E.elapsed=1.52;const fresh=H.snap(seq+1);a(chain(fresh).some(f=>f.id===second.id));
 const m41=ring(fresh).find(f=>f.k==='sheetfx');
 a(m41);a.equal(m41.lane,ln);a.equal(m41.x0,ft.x);
 const pose=[1,2,3].map(i=>H.api.K.pose(i,.54));
 const local=H.hop(second,.43);
 return {before,fresh,secondId:second.id,actual:u1.x,announced:X(.49),source:second.x0,lane,
  hp:H.E.units.map(v=>[v.uid,v.hp]),pose:JSON.stringify(pose),local};
}
function endpoint(draw, start, end,lane,width,atlas){
 if(atlas){
  const row=draw.find(v=>v.kind==='chain');a(row);a.equal(row.x,start*width);
  a(Math.abs(row.y-(140+lane*50+(start+end)*width/160+2))<1e-8);
 }else{
  const row=draw.find(v=>v.kind==='zig');a(row);a.equal(row.args[0],start*width);a.equal(row.args[2],end*width);
 }
}
function run(T,P){
 const H=context(T,P.width,'fresh-A',true,P.atlas),G=context(T,P.width,'fresh-A',false,P.atlas);
 const S=scene(H,P,1);
 a.equal(G.api.guest(S.before),true);
 let guestF=G.E.af285Fx.find(f=>f.id===S.secondId);a(guestF);
 const before=G.hop(guestF,.43);endpoint(before,1-S.source,1-S.announced,S.lane,P.width,P.atlas);
 a.equal(G.api.guest(S.fresh),true);
 guestF=G.E.af285Fx.find(f=>f.id===S.secondId);a(guestF);
 const fresh=G.hop(guestF,.43);
 endpoint(fresh,1-S.source,1-(T===candidate?S.actual:S.announced),S.lane,P.width,P.atlas);
 const M=G.read();a.equal(M.filter(f=>f.kind==='sheet4').length,1);
 const expectedShade=G.E.af285Fx.find(f=>f.k==='sheetfx'&&f.card==='af37_ates_buyucusu');
 const m41=M.find(f=>f.kind==='sheet4');a.equal(m41.x,expectedShade.x0*P.width);
 const until=guestF.t0+guestF.life;
 const expired=G.read(until+.0001);
 // Only already-confirmed M49 events have their original t0/life. Third hop starts later,
 // so assert the second object is no longer dispatched via a one-record guest scene.
 const subset={...S.fresh,snapshotSeq:3,elapsed:until+.0001,af285Fx:[]};
 a.equal(G.api.guest(subset),true);a.equal(G.read().length,0);
 H.api.af285ResetBattleEffects();G.api.af285ResetBattleEffects();
 a.equal(H.E.AF285_LATER.length,0);a.equal(H.E.af285Fx.length,0);a.equal(G.E.af285Fx.length,0);
 const prevHits=H.hits.slice();
 H.E.elapsed=2;H.api.step();a.deepEqual(H.hits,prevHits);
 H.W.__AFPOnlineContext.matchId='fresh-B';G.W.__AFPOnlineContext.matchId='fresh-B';G.W.__AFPOnlineContext.lastAppliedSnapshot=0;
 const B=scene(H,P,1);
 a.equal(G.api.guest(B.fresh),true);
 a.notEqual(B.secondId,S.secondId);
 const freshB=G.E.af285Fx.find(f=>f.id===B.secondId);a(freshB);
 endpoint(G.hop(freshB,.43),1-B.source,1-(T===candidate?B.actual:B.announced),B.lane,P.width,P.atlas);
 return {S,B,before,fresh,m41,expired,prevHits,roots:H.roots};
}
let cases=0,wireChanged=0,remoteCorrected=0;
const fields=['a','b','card','id','k','lane','life','t0','team','x0','x1'];
for(const width of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const atlas of [false,true])for(const mode of ['stationary','moving','root-only']){
 const p={width,lane,team,atlas,mode},x=run(stock,p),y=run(candidate,p);
 for(const k of ['before','m41','prevHits','roots'])a.deepEqual(x[k],y[k]);
 for(const k of ['S','B']){
  a.deepEqual({...x[k],fresh:null},{...y[k],fresh:null});
  a.deepEqual(ring(x[k].fresh),ring(y[k].fresh));
  const B=x[k].fresh.af285Fx,C=y[k].fresh.af285Fx;a.equal(B.length,C.length);
  for(let i=0;i<B.length;i++){
   if(B[i].id===x[k].secondId){a.deepEqual(Object.keys(C[i]).sort(),fields);a.deepEqual({...B[i],x1:null},{...C[i],x1:null});if(B[i].x1!==C[i].x1)wireChanged++;}
   else a.deepEqual(B[i],C[i]);
  }
 }
 if(mode==='stationary')a.deepEqual(x.fresh,y.fresh);else{a.notDeepEqual(x.fresh,y.fresh);remoteCorrected++;}
 cases++;
}
console.log(JSON.stringify({cases,wireChanged,remoteCorrected,base:baseline,expectedFullSha:stock.digest,fullSize:stock.n+26,delta:26,
 scope:'Exact M41-corrected input and one guarded M49 in-memory replacement; real snapshot receiver, effect FX transport and animation formulas, synthetic valid snapshots/clocks/mock Canvas. No packet injection beyond ordinary fresh snapshots, real network, browser, HTML write, or gameplay edit.'},null,2));
