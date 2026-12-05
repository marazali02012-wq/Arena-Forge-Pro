'use strict';
// Isolated guest match fixture, real ticks and unit/FX functions; no live services.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);
const hook='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const inj=`
window.afM08QA=(()=>{
 const id='af37_golge_suikastci';let g=null,paints=[],drawMap;
 const drawImage=ctx.drawImage;
 ctx.drawImage=function(img,...a){
   const r=drawImage.call(this,img,...a);
   const type=drawMap?.get(img.src)||(img.naturalWidth===704&&img.naturalHeight===64?'cut3d':img.naturalWidth===576&&img.naturalHeight===56?'needle':img.naturalWidth===1024&&img.naturalHeight===640?'fbx':null);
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
 function stats(u){return {uid:u.uid,x:u.x,atk:u.atk,hp:u.hp,lane:u.lane};}
 function srcMap(){
    const a=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
    return new Map([[AF285_FXLIB.fx_shadow_strike.src,"shadow-X"],...['fx_shadow_strike','slash_arc','dagger_stab','sparks_light','heavy_impact','summon_circle','summon_circle_red'].filter(k=>a[k]).map(k=>{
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
    let seed=0x310008;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310008;af330State=0x310008;
    const art=af342GetArenaArt(af349ArenaKeyForCurrentMode());if(art?.image)await art.image.decode();
    af285ResetBattleEffects();AFX.clear();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(mode==='other'?'afn_alize_bicakli':id,team,lane,x,1);
    actor._af264Born=1; // isolated active cast; actual passive is tested separately
    const front=make('af37_kilicli_asker',foe,lane,x+dir*(['basic','shield','kill','other'].includes(mode)?.032:.13),2);
    front.hp=1500;
    if(['basic','shield','kill','empty','other'].includes(mode)){actor.cd=.12;actor._af285R=Infinity;}
    if(mode==='shield'){front.absorb=999;front.absorbUntil=25;}
    if(mode==='kill')front.hp=1;
    const bow=make('af37_orman_okcu',foe,lane,x+dir*.20,3);bow.hp=2600;
    const shield=make('af37_agir_zirhli',foe,lane,x+dir*.26,4);shield.hp=2000;
    const outLane=make('af37_orman_okcu',foe,(lane+1)%3,x+dir*.12,5);outLane.hp=100;
    const far=make('af37_orman_okcu',foe,lane,x+dir*.30,6);far.hp=100;
    if(mode==='empty'){front.lane=(lane+1)%3;shield.lane=(lane+1)%3;far.lane=(lane+1)%3;}
    const target=mode==='soft'||mode==='cancel'?bow:front;
    units=[actor,front,shield,outLane,far,...(mode==='soft'||mode==='cancel'?[bow]:[])];
    g={actor,target,mode,hits:[],normal:[],events:[],cancel:false,errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {actor:stats(actor),target:stats(target),units:units.map(stats),terrain:af349ArenaKeyForCurrentMode(),vis:af320Resolve(actor).kind};
  },
  step(){stop();paints=[];enemyClock=0;eventClock=0;
    const u=g.actor,P=af285PoseOf(u);
    if(g.mode==='cancel'&&P?.s===1&&!g.cancel){u.stunUntil=elapsed+12;g.cancel=true;}
    tick(last+40);stop();
    const q=af285PoseOf(u),v=u._vis;
    for(const f of af285Fx.filter(f=>f.card===id))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,k:f.k,age:f.t0,life:f.life,x:f.x0,x1:f.x1,first:f.a,b:f.b,lib:f.k==='lib'?AF285_LIBKEYS[Math.floor(f.a)]:null});
    return {t:elapsed,phase:q?.s||0,p:q?.p||0,u:stats(u),target:stats(g.target),units:units.map(stats),
      kind:u._af285C?.data?.t?.uid||null,paints:paints.slice(),hits:g.hits.slice(),normal:g.normal.slice(),events:g.events.slice(),cancel:g.cancel,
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
  await p.waitForFunction(()=>window.afp309BootReady===true&&!!window.afM08QA,{},{timeout:90000});
  await p.locator('button[data-act="guest"]').first().click();await p.locator('button[data-act="guest"]').first().waitFor({state:'hidden'});
  await p.evaluate(()=>afM08QA.begin());
  await p.waitForFunction(()=>afM08QA.ready(),{},{timeout:60000});
  const cases=[['ally',1,740,'basic','plain'],['enemy',1,800,'basic','night'],['ally',0,740,'basic','night'],['enemy',2,800,'basic','plain'],['ally',2,800,'basic','plain'],['enemy',0,740,'basic','night'],['ally',1,740,'shield','plain'],['enemy',1,800,'kill','night'],['ally',1,740,'empty','plain'],['enemy',1,740,'other','night'],['ally',1,740,'soft','plain'],['enemy',2,800,'cancel','night']];
  cases.push(['enemy',1,800,'soft','night'],['ally',0,740,'soft','night'],['enemy',0,740,'hard','plain'],['ally',2,800,'hard','plain'],['ally',1,740,'cancel','plain']);
  const result=[];
  for(const [team,lane,width,mode,terrain] of (process.env.ONE?cases.slice(0,1):process.env.MODE?cases.filter(c=>c[3]===process.env.MODE):cases)){
   await p.setViewportSize({width,height:360});
   const label=[team,lane,width,mode,terrain].join('-');
   const init=await p.evaluate(v=>afM08QA.setup(...v),[team,lane,mode,terrain]);
   await p.waitForFunction(()=>afM08QA.ready(),{},{timeout:60000});
   const trace=[],seen=new Set(),motion=['basic','soft'].includes(mode)&&lane===1,dir=path.join(out,'motion',mode,team);
   if(process.env.CAPTURE!=='0'&&motion)fs.mkdirSync(dir,{recursive:true});
   for(let i=0;i<50;i++){
    const prior=trace.at(-1);const row=await p.evaluate(()=>afM08QA.step());trace.push(row);
    const key=process.env.STILLS==='1'&&(row.paints.some(p=>p.type==='needle')?'needle-'+i:i===0?'start':mode==='basic'&&row.target.hp<(prior?.target.hp??init.target.hp)?'basic-hit-'+trace.reduce((a,r,j)=>a+(j>0&&r.target.hp<trace[j-1].target.hp?1:0),0):row.phase===1&&row.p>=.55?'wind':row.phase===2&&row.p>=.30?'cast':row.hits.length&&row.t-row.hits[0].t<.09?'hit':row.hits.length&&row.t-row.hits[0].t<.26?'recover':i===31?'late':null);
    if(process.env.CAPTURE!=='0'&&motion)fs.writeFileSync(path.join(dir,String(i).padStart(4,'0')+'.png'),Buffer.from(await p.evaluate(()=>document.getElementById('gameCanvas')?.toDataURL().split(',')[1]||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0].toDataURL().split(',')[1]),'base64'));
    if(process.env.CAPTURE!=='0'&&key&&!seen.has(key)){seen.add(key);await p.screenshot({path:path.join(out,label+'-'+key+'.png')});}
   }
   result.push({label,mode,team,width,init,trace});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(result));
   assert.ok(trace.every(z=>z.errors===0));
   const last=trace.at(-1);
   if(['soft','hard'].includes(mode)){
    assert.equal(last.hits.length,1,label);const h=last.hits[0],sign=team==='ally'?1:-1;
    assert.equal(h.uid,init.target.uid,label);
    assert.ok(sign*(h.targetX-h.x)>0&&Math.abs(h.x-init.actor.x)<.22,label);
    assert.ok(Math.abs(h.amt-init.actor.atk*(mode==='soft'?1.5:1.2))<1e-6,label);
    assert.ok(last.events.some(z=>z.k==='shadow_dash'),label);
   }
   if(mode==='cancel')assert.ok(last.cancel&&last.hits.length===0&&last.u.x===init.actor.x,label);
   if(mode==='basic')assert.ok(last.normal.filter(x=>x.after<x.before).length>=2&&!last.hits.length&&!last.events.length,label);
   if(mode==='shield')assert.ok(last.normal.length&&last.normal.every(x=>x.after===x.before),label);
   if(mode==='empty')assert.equal(last.normal.length,0,label);
   console.log(label,JSON.stringify({start:init.actor,final:last.u,hits:last.hits,events:last.events,paintKinds:[...new Set(trace.flatMap(t=>t.paints.map(c=>c.type)))]}));
  }
  assert.deepEqual(e,[]);
 }finally{await br?.close();server.close();}
}
run().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'error.txt'),String(e.stack||e));process.exitCode=1;});
