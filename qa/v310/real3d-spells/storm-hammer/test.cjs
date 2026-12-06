'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g, crest, onset, onsetSrc, layer;
 if(typeof afV310RealHammerRender==='function'){
  const h=afV310RealHammerRender;
  afV310RealHammerRender=function(f,now,pre){
   const r=h(f,now,pre);
   if(g&&r){const receipt=afV310RealHammerHits.get(f.ev),m=afV310RealHammerMeshes.get(afV310RealSpellSurface);
    crest.push([pre?'pre':'hit',receipt?.main?.x??null,receipt?.main?.damaged??null,receipt?.side.map(x=>x.x)??[],m.main.count,m.sparks.count]);
   }return r;
  };
 }
 const paint=ctx.drawImage,real=draw;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&afV310RealSpellSurface&&a[0]===afV310RealSpellSurface.canvas)layer++;
  else if(g&&onsetSrc&&a[0]?.src===onsetSrc)onset.push(a.slice(1));
  return paint.apply(this,a);
 };
 function unit(uid,team,lane,x){
  const type='af37_kilicli_asker',h=heroStats(type);
  return {uid,team,heroType:type,lane,x,hp:700,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,
   attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:elapsed,showLabelUntil:0,
   facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 return {
  layoutWidth(){resize(true);return W;},
  lose(){this.ref=afV310RealSpellSurface;this.ext=this.ref.gl.getExtension('WEBGL_lose_context');if(!this.ext)return false;this.ext.loseContext();return true;},
  gone(){return !!this.ref?.lost();},
  restore(){this.ext.restoreContext();},
  restored(){return afV310RealSpellSurface===undefined;},
  start(){const ss=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
   onsetSrc=ss.afnew_va_bolt?.src??ss.electric_sparks?.src;if(onsetSrc?.[0]==='@')onsetSrc=ss[onsetSrc.slice(1)].src;
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310MeteorAtlas==='undefined'||afV310MeteorAtlas.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const make=t=>af332MakeSide(t,'valen',12,t==='enemy'?{abil:2,lv:12}:null,['va_bolt'],{va_bolt:lv});
   const foe=team==='ally'?'enemy':'ally',side=make(team),other=make(foe),dir=team==='ally'?1:-1;
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const main=unit(1,foe,lane,.50),adj=unit(2,foe,lane,.50+dir*.061),
     far=unit(3,foe,lane,.50+dir*.137),cross=unit(4,foe,(lane+1)%3,.50),
     friend=unit(5,team,lane,.50-dir*.10),adj2=unit(6,foe,lane,.50-dir*.057);
   main.maxHp=850;far.maxHp=600;far.hp=600;adj2.maxHp=670;adj2.hp=670;
   const tracked=[main,adj,far,cross,friend,adj2];units=(mode==='empty'?[cross,friend]:tracked).slice();
   if(mode==='immune')adj.immuneUntil=12;
   if(mode==='primaryimmune')main.immuneUntil=12;
   if(mode==='shield'){adj.absorb=300;adj.absorbUntil=12;}
   if(mode==='lethal')adj.hp=8;
   if(mode==='prior')adj.stunUntil=12;
   if(mode==='moving')main.speed=.06;
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,.50,side),ev=side.events.at(-1)??{sp:af334Eff(side.abil[0].sp,lv),mods:af332Mods(side),hits:0};
   g={team,lane,lv,mode,side,other,tracked,ev,errors,idx:0};
   crest=[];onset=[];layer=0;draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof afV310RealHammerRender==='function'?1:0,
     picked:ev.target?.uid??0,base:ev.sp.ops[0].a,cc:ev.mods.cc};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||i<25||[27,30,36,40,43,46].includes(i);
   crest=[];onset=[];layer=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(g.mode==='retarget'&&i===3)g.tracked[0].lane=(g.lane+2)%3;
   if(g.mode==='castdeath'&&i===3)g.tracked[0].hp=0;
   if(g.mode==='fizzle'&&i===3)for(const j of [0,1,2,5])g.tracked[j].lane=(g.lane+2)%3;
   tick(last+40);stop();
   return {now:elapsed,render:g.draw,crest,onset,layer,fizzle:!!g.ev.fizzled,hp:g.tracked.map(u=>u.hp),marks:g.tracked.map(u=>u.stunUntil||0),
    vis:g.tracked.map(u=>u._vis?[u._vis.x,u._vis.y,u._vis.px]:null),target:g.ev.target?.uid??0,hits:g.ev.hits,absorb:g.tracked.map(u=>u.absorb||0),
    state:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0,u.cd]),portal:[allySharedHP,enemySharedHP],
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],
    casts:[af327S.casts,af327E.casts],errors:(window.__arenaForgeTickErrors||0)-g.errors};
   },
  steps(n,full){return Array.from({length:n},()=>this.step(full));},
  frame(){return ctx.canvas.toDataURL('image/png').split(',')[1];}
 };
})();\n`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const page=src.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  p.setDefaultTimeout(120000);
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());
  const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
  cases.push(['ally',1,7,740,'preview'],['enemy',1,7,800,'preview'],['ally',1,7,800,'primaryimmune'],['enemy',2,7,800,'fizzle'],['ally',2,7,740,'empty'],
   ['enemy',1,7,800,'immune'],['ally',0,7,740,'lethal'],['ally',0,7,800,'retarget'],
   ['enemy',0,7,740,'castdeath'],['ally',2,7,800,'shield'],['enemy',2,7,800,'prior'],['ally',0,7,800,'moving']);
  cases.sort((a,b)=>a[3]-b[3]);
  const prior=path.join(out,'partial.json');
  const rows=process.env.RESUME&&fs.existsSync(prior)?JSON.parse(fs.readFileSync(prior,'utf8')).rows:[];
  for(const [team,lane,lv,width,mode] of cases){
   const key=[team,lane,lv,width,mode].join('-');
   if(rows.some(r=>r.key===key))continue;
   if(process.env.ONLY&&!key.startsWith(process.env.ONLY))continue;
   if(process.env.SELECT&&!new RegExp(process.env.SELECT).test(key))continue;
   await p.setViewportSize({width,height:360});
   await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,mode!=='empty',key+' native blocked cast');
   assert.equal(pre.atlas,changed?1:0);
   const shots=process.env.LOSS?[4,8,12,14,16,22]:record&&mode==='preview'&&(!process.env.CAPTURE||new RegExp(process.env.CAPTURE).test(key))?
      (process.env.QUICK?[2,4,6,8,10,12,15,18,22,28]:Array.from({length:28},(_,i)=>i)):[];
   if(shots.length)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots,46]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==46)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
    if(process.env.LOSS&&stop===4){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
    if(process.env.LOSS&&stop===12){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
   }
   assert.equal(tr.at(-1).errors,0);
   const end=tr.at(-1),imp=tr.find(r=>r.hits),initial=[700,mode==='lethal'?8:700,600,700,700,670];
   assert.equal(pre.base,40,key);
   assert.equal(pre.picked,mode==='empty'?0:1,key);
   assert.equal(end.target,mode==='empty'||mode==='fizzle'?0:(mode==='castdeath'||mode==='retarget')?2:1,key);
   assert.equal(end.hp[3],700,key);assert.equal(end.hp[4],700,key);
   const victim=end.target-1;
   if(mode==='empty'||mode==='fizzle'){
    assert.ok(tr.every(r=>r.onset.length===0&&r.hp.every((h,i)=>h===initial[i])),key);
    if(mode==='fizzle')assert.ok(end.fizzle,key);
    assert.ok(tr.every((r,i)=>r.crest.length===(changed&&!process.env.BROKEN&&mode==='fizzle'&&i<3?1:0)),key);
   }else{
    assert.ok(tr.some(r=>r.onset.length>0),key+' original impact');
    assert.equal(imp.hp[victim]===initial[victim],mode==='primaryimmune',key);
    assert.ok(Math.abs(imp.marks[victim]-imp.now-(lv>=4?1.6:1)*pre.cc)<1e-7,key+' native target stun');
    assert.deepEqual(imp.marks.filter((m,i)=>i!==victim&&m>0),mode==='prior'?[12]:[],key+' other target not stunned');
    if(mode==='preview')assert.deepEqual(imp.hp.map((h,i)=>h<initial[i]),[true,true,false,false,false,true]);
    const touches=imp.hp.map((h,i)=>i!==victim&&h<initial[i]&&!(i===0&&mode==='castdeath'));
    if(mode==='immune'||mode==='shield')assert.equal(touches[1],false,key);
    if(mode==='shield')assert.ok(imp.absorb[1]<300,key);
    if(mode==='retarget'||mode==='castdeath')assert.ok(touches[2],key+' actual new area');
    for(const [i,r] of tr.entries())if(r.render){
     const active=r.now<imp.now||r.now-imp.now<=.37;
     const enabled=changed&&!process.env.BROKEN&&!(process.env.LOSS&&i>4&&i<=12);
     assert.equal(r.crest.length,active&&enabled?1:0,JSON.stringify({key,i,now:r.now,crest:r.crest}));
     assert.equal(r.layer,r.crest.length,key+' single composite');
     for(const [phase,x,landPaid,side,solid,shards] of r.crest){
      assert.ok(solid>=1500&&solid<4000&&shards>0&&shards<400,key);
      if(phase==='hit'){
       assert.equal(x,imp.state[victim][0],key+' resolved target position');assert.equal(landPaid,mode!=='primaryimmune',key);
       assert.equal(side.length,lv>=7?touches.filter(Boolean).length:0,key+' side paid');
      }
     }
    }
   }
   rows.push({key,pre,tr});fs.writeFileSync(path.join(out,'partial.json'),JSON.stringify({low,rows}));console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
