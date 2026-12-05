'use strict';
// Isolated guest match fixture, real ticks and unit/FX functions; no live services.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);
const hook='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const inj=`
window.afM09QA=(()=>{
 const id='af37_cuce_savasci';let g=null,paints=[],drawMap;
 let oldShell=0,charge=0,dizzy=0;
 let volume=[];
 const rawFill=ctx.fill,m09colors=new Set(['#7f9fb0','#b7ced5','#e6ecdf','#71969e','#956c52','#d1a272','#f6d39a','#b0805d']);
 ctx.fill=function(...a){if(g&&m09colors.has(this.fillStyle)){const v=this.getTransform();volume.push([this.fillStyle,Math.round(v.e/DPR*100)/100,Math.round(v.f/DPR*100)/100,Math.sign(v.a)]);}return rawFill.apply(this,a);};
 const rawStroke=ctx.stroke;
 ctx.stroke=function(...a){if(g&&this.strokeStyle==='#ffe2a0'&&this.lineWidth===2.4)oldShell++;return rawStroke.apply(this,a);};
 for(const [key,t] of [['hammer_raise','charge'],['dizzy','dizzy']]){
    const d=AF285_CUE[key];
    AF285_CUE[key]=function(u,...args){if(g){if(t==='charge')charge++;else if((u._af285Dizzy||0)>elapsed&&(u.stunUntil||0)>elapsed)dizzy++;}
      return d.call(this,u,...args);};
 }
 const drawImage=ctx.drawImage;
 ctx.drawImage=function(img,...a){
   const r=drawImage.call(this,img,...a);
   const type=drawMap?.get(img.src)||(img.naturalWidth===800&&img.naturalHeight===76?'forge':img.naturalWidth===592&&img.naturalHeight===60?'metal':null);
   if(g&&type&&a.length===8&&this.globalAlpha>0){const t=this.getTransform();
    paints.push({type,x:t.e/DPR,y:t.f/DPR,flip:Math.sign(t.a),a:a.map(v=>Math.round(v*100)/100)});}
   return r;
 }
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const orig=af285Dmg;
 af285Dmg=function(u,v,amt,...a){const before=v.hp,r=orig.call(this,u,v,amt,...a);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,t:elapsed,before,after:v.hp,amt,x:u.x,targetX:v.x});return r;};
 const apply=af323ApplyHit;
 af323ApplyHit=function(u,v,d,a){const b=v.hp,r=apply.apply(this,arguments);if(g&&u===g.actor)g.normal.push({uid:v.uid,t:elapsed,before:b,after:v.hp,damage:d,ambush:!!a});return r;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card);
   const hp=uid===1?s.hp:5000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:10000,
      attackPeriod:s.period,phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed-4,
      showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function stats(u){return {uid:u.uid,x:u.x,atk:u.atk,hp:u.hp,lane:u.lane,stun:u.stunUntil||0,gate:u._af285StunGate||0,dizzy:u._af285Dizzy||0};}
 function srcMap(){
    const a=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
    return new Map([[AFP298_SHEETS[8],"oldForge"],[AF285_FXLIB.fx_shadow_strike.src,"shadow-X"],...['fx_shadow_strike','slash_arc','dagger_stab','sparks_light','heavy_impact','summon_circle','summon_circle_red'].filter(k=>a[k]).map(k=>{
       const s=a[k].src;return [s.startsWith('@')?a[s.slice(1)].src:s,k];})]);
 }
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('engine not running'); drawMap=srcMap();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  async setup(team,lane,mode,terrain){
    stop();playing=true;gameMode='arena';battlePaused=false;gameSpeed=1;elapsed=10;
    profile.battles=0;profile.worldLevel=terrain==='night'?4:1;
    let seed=0x310009;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310009;af330State=0x310009;
    const art=af342GetArenaArt(af349ArenaKeyForCurrentMode());if(art?.image)await art.image.decode();
    af285ResetBattleEffects();AFX.clear();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(mode==='other'?'af37_kristal_golem':id,team,lane,x,1);
    const front=make('af37_kilicli_asker',foe,lane,x+dir*(['basic','other','absorb','lethal'].includes(mode)?.032:.043),2);
    front.hp=1500;
    const fast=make('af37_orman_okcu',foe,lane,x+dir*.069,3);fast.hp=2400;fast.speed=.018;
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.048,4);
    const far=make('af37_agir_zirhli',foe,lane,x+dir*.25,5);
    if(['basic','other','absorb','lethal','empty'].includes(mode)){actor.cd=1.18;actor._af285R=Infinity;}
    if(mode==='absorb'){front.absorb=999;front.absorbUntil=25;}
    if(mode==='lethal')front.hp=1;
    if(mode==='empty'){front.lane=(lane+1)%3;far.lane=(lane+1)%3;}
    if(mode==='gate')front._af285StunGate=25;
    if(mode==='prefer')fast._af285StunGate=25;
    if(mode==='immune')front.immuneUntil=25;
    const pair=['fast','prefer'].includes(mode);
    const target=mode==='fast'?fast:front;
    units=[actor,front,other,far,...(pair?[fast]:[])];
    if(${process.env.REDUCE==='1'}){const orig=af328S;af328S=(k,...a)=>k==='reduceFx'||orig(k,...a);}
    g={actor,target,mode,hits:[],normal:[],events:[],cancel:false,errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {actor:stats(actor),target:stats(target),units:units.map(stats),terrain:af349ArenaKeyForCurrentMode(),vis:af320Resolve(actor).kind};
  },
  step(){stop();paints=[];volume=[];oldShell=0;charge=0;dizzy=0;enemyClock=0;eventClock=0;
    const u=g.actor,P=af285PoseOf(u);
    if((g.mode==='cancel'||g.mode==='vanish')&&P?.s===1&&!g.cancel){if(g.mode==='cancel')u.stunUntil=elapsed+12;else units=units.filter(o=>o!==g.target);g.cancel=true;}
    tick(last+40);stop();
    const q=af285PoseOf(u),v=u._vis,st=u._af321;
    const anim=st?.K&&st?.M&&st?.V?(()=>{
      const b=AF321.BONES,rig=st.K.rig,r=(bone,p)=>AF321.bonePoint(st.K,st.M,bone,p[0],p[1],st.V).map(n=>Math.round(n*100)/100);
      return {src:st.P.m09Pose?.[8]??null,fp:st.P.m09Pose?.[9]??null,
        left:r(b.FA[0],rig.hL),right:r(b.FA[1],rig.hR),hammer:rig.w?.[0]?.c?r(b.WP[0],rig.w[0].c):null,
        footL:r(b.SH[0],rig.fL),footR:r(b.SH[1],rig.fR),body:r(b.CHEST,rig.nk),tau:st.tau,ground:v?.y??null};
    })():null;
    for(const f of af285Fx.filter(f=>f.card===id))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,k:f.k,age:f.t0,life:f.life,x:f.x0,x1:f.x1,first:f.a,b:f.b,lib:f.k==='lib'?AF285_LIBKEYS[Math.floor(f.a)]:null});
    return {t:elapsed,phase:q?.s||0,p:q?.p||0,u:stats(u),target:stats(g.target),units:units.map(stats),
      anim,volume:volume.slice(),kind:u._af285C?.data?.t?.uid||null,oldShell,charge,dizzy,paints:paints.slice(),hits:g.hits.slice(),normal:g.normal.slice(),events:g.events.slice(),cancel:g.cancel,
      vis:v?{x:v.x,y:v.y,px:v.px}:null,errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  end(){stop();g=null;playing=false;}
 };
})();
`;
async function run(){
 fs.mkdirSync(out,{recursive:true}); const raw=fs.readFileSync(file,'utf8');assert.equal(raw.split(hook).length,2);
 const s=raw.replace(hook,inj+hook);
 const server=createServer((_,r)=>{r.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});r.end(s)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r)); let br;
 try{
  br=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
  const p=await br.newPage({viewport:{width:740,height:360}}),e=[];
  p.on('pageerror',x=>e.push(String(x)));
  await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');let n=344003;Math.random=()=>{n=(Math.imul(n,1664525)+1013904223)>>>0;return n/4294967296;};});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.afM09QA,{},{timeout:90000});
  await p.locator('button[data-act="guest"]').first().click();await p.locator('button[data-act="guest"]').first().waitFor({state:'hidden'});
  await p.evaluate(()=>afM09QA.begin());
  await p.waitForFunction(()=>afM09QA.ready(),{},{timeout:60000});
  const cases=[['ally',1,740,'basic','plain'],['enemy',1,800,'basic','night'],['ally',0,740,'basic','night'],['enemy',2,800,'basic','plain'],['ally',2,800,'basic','plain'],['enemy',0,740,'basic','night'],['ally',1,740,'absorb','plain'],['enemy',1,800,'lethal','night'],['ally',1,740,'empty','plain'],['enemy',1,740,'other','night'],['ally',1,740,'hard','plain'],['enemy',2,800,'cancel','night']];
  cases.push(['enemy',1,800,'hard','night'],['ally',0,740,'hard','night'],['enemy',0,740,'fast','night'],
    ['ally',2,800,'immune','plain'],['ally',1,740,'vanish','plain'],['ally',1,740,'gate','night']);
  if(process.env.WARM){await p.setViewportSize({width:800,height:360});await p.evaluate(()=>afM09QA.setup("enemy",1,"empty","night"));await p.waitForFunction(()=>afM09QA.ready(),{},{timeout:60000});}
  const result=[];
  for(const [team,lane,width,mode,terrain] of (process.env.ONE?cases.slice(0,1):process.env.MODE?cases.filter(c=>c[3]===process.env.MODE):cases)){
   await p.setViewportSize({width,height:360});
   const label=[team,lane,width,mode,terrain].join('-');
   const init=await p.evaluate(v=>afM09QA.setup(...v),[team,lane,mode,terrain]);
   await p.waitForFunction(()=>afM09QA.ready(),{},{timeout:60000});
   const trace=[],seen=new Set(),motion=['basic','hard'].includes(mode)&&lane===1,dir=path.join(out,'motion',mode,team);
   if(process.env.CAPTURE!=='0'&&motion)fs.mkdirSync(dir,{recursive:true});
   for(let i=0;i<70;i++){
    const prior=trace.at(-1);const row=await p.evaluate(()=>afM09QA.step());trace.push(row);
    const key=row.paints.some(p=>p.type==='needle')?'needle-'+i:i===0?'start':mode==='basic'&&row.target.hp<(prior?.target.hp??init.target.hp)?'basic-hit-'+trace.reduce((a,r,j)=>a+(j>0&&r.target.hp<trace[j-1].target.hp?1:0),0):row.phase===1&&row.p>=.55?'wind':row.phase===2&&row.p>=.30?'cast':row.hits.length&&row.t-row.hits[0].t<.09?'hit':row.hits.length&&row.t-row.hits[0].t<.26?'recover':i===31?'late':null;
    if(process.env.CAPTURE!=='0'&&motion&&i<55)fs.writeFileSync(path.join(dir,String(i).padStart(4,'0')+'.jpg'),
     Buffer.from(await p.evaluate(()=>document.getElementById('gameCanvas')?.toDataURL('image/jpeg',.96).split(',')[1]||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0].toDataURL('image/jpeg',.96).split(',')[1]),'base64'));
    if(process.env.STILLS==='1'&&key&&!seen.has(key)){seen.add(key);await p.screenshot({path:path.join(out,label+'-'+key+'.png')});}
   }
   result.push({label,mode,team,width,init,trace});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(result));
   assert.ok(trace.every(z=>z.errors===0));
   const last=trace.at(-1);
   if(['hard','fast','prefer','gate','immune'].includes(mode)){
    assert.equal(last.hits.length,1,label);const h=last.hits[0];
    assert.equal(h.uid,init.target.uid,label);
    assert.ok(Math.abs(h.amt-init.actor.atk*.7)<1e-6,label);
    assert.ok(last.events.some(z=>z.k==='hammer_smash'),label);
    if(['hard','fast','prefer'].includes(mode)){
      assert.ok(Math.abs(last.target.stun-h.t-.6)<1e-6,label);
      assert.ok(Math.abs(last.target.gate-last.target.stun-2.5)<1e-6,label);
    }else assert.equal(last.target.stun,0,label);
   }
   if(['cancel','vanish'].includes(mode))assert.ok(last.cancel&&last.hits.length===0&&last.events.every(e=>['label','fizzle'].includes(e.k)),label);
   if(mode==='basic')assert.deepEqual(last.normal.map(h=>h.before-h.after),[18,18],label);
   if(mode==='absorb')assert.ok(last.normal.length>0&&last.normal.every(x=>x.after===x.before),label);
   if(mode==='empty')assert.equal(last.normal.length,0,label);
   if(mode==='lethal')assert.equal(last.normal[0]?.after,0,label);
   if(mode==='other')assert.ok(last.normal.some(x=>x.after<x.before),label);
   console.log(label,JSON.stringify({start:init.actor,final:last.u,hits:last.hits,events:last.events,paintKinds:[...new Set(trace.flatMap(t=>t.paints.map(c=>c.type)))]}));
  }
  assert.deepEqual(e,[]);
 }finally{await br?.close();server.close();}
}
run().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'error.txt'),String(e.stack||e));process.exitCode=1;});
