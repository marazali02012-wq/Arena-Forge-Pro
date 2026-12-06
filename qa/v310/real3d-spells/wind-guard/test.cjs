'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g, crest, generic, onset, onsetSrc,pushes;
 const push=af327Push;af327Push=function(u,d,t){const before=u.x,m=push(u,d,t);if(g&&pushes)pushes.push([u.uid,before,u.x,d,t]);return m;};
 const paint=ctx.drawImage,real=draw;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&typeof afV310RealSpellSurface!=='undefined'&&afV310RealSpellSurface&&a[0]===afV310RealSpellSurface.canvas){const g3=afV310RealSpellSurface;crest.push([g3.vertices,g3.canvas.width,g3.canvas.height,...a.slice(1)]);}
  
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
  start(){const ss=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
   onsetSrc=ss.afnew_va_storm?.src??ss.shield_bubble?.src;if(onsetSrc?.[0]==='@')onsetSrc=ss[onsetSrc.slice(1)].src;
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310MeteorAtlas==='undefined'||afV310MeteorAtlas.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const make=t=>af332MakeSide(t,'valen',12,t==='enemy'?{abil:2,lv:12}:null,['va_storm'],{va_storm:lv});
   const foe=team==='ally'?'enemy':'ally',side=make(team),other=make(foe),dir=team==='ally'?1:-1;
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const pos=x=>team==='ally'?x:1-x;
   const main=unit(1,foe,lane,pos(.18)),rim=unit(2,foe,lane,pos(.30)),
     far=unit(3,foe,lane,pos(.31)),cross=unit(4,foe,(lane+1)%3,pos(.23)),
     friend=unit(5,team,lane,pos(.22)),outer=unit(6,foe,lane,pos(.104));
   const tracked=[main,rim,far,cross,friend,outer];units=(mode==='empty'?[far,cross,friend]:tracked).slice();
   if(mode==='immune')rim.immuneUntil=12;
   if(mode==='lethal')rim.hp=5;
   if(mode==='barrier')rim.isBarrier=true;
   if(mode==='shield'){rim.absorb=300;rim.absorbUntil=12;}
   if(mode==='gone')af327Own(side)[lane]=0;
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,.50,side),ev=side.events.at(-1)??{sp:af334Eff(side.abil[0].sp,lv),mods:af332Mods(side),hits:0};
   g={team,lane,lv,mode,side,other,tracked,ev,errors,idx:0};
   crest=[];generic=[];onset=[];draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof afV310RealWindDraw==='function'?1:0,
     base:ev.sp.ops[0].a,dist:ev.sp.ops[1].d,cc:ev.mods.cc, pos:tracked.map(u=>u.x)};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||i<22||[24,27,29,31,33,35].includes(i);
   crest=[];generic=[];onset=[];pushes=[];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   tick(last+40);stop();
   return {now:elapsed,render:g.draw,crest,onset,pushes,hp:g.tracked.map(u=>u.hp),marks:g.tracked.map(u=>u.stunUntil||0),
    vis:g.tracked.map(u=>u._vis?[u._vis.x,u._vis.y,u._vis.px]:null),target:g.ev.target?.uid??0,hits:g.ev.hits,absorb:g.tracked.map(u=>u.absorb||0),
    state:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0,u.cd]),portal:[allySharedHP,enemySharedHP],
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],
    casts:[af327S.casts,af327E.casts],errors:(window.__arenaForgeTickErrors||0)-g.errors};
   },
  lose(){this.lostSurface=afV310RealSpellSurface;this.ext=this.lostSurface.gl.getExtension('WEBGL_lose_context');if(!this.ext)return false;this.ext.loseContext();return true;},
  contextGone(){return !!this.lostSurface?.lost();},
  restore(){this.ext.restoreContext();},
  contextRestored(){return afV310RealSpellSurface===undefined;},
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
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());
  const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
  cases.push(['ally',1,7,740,'preview'],['enemy',1,7,800,'preview'],['ally',2,7,740,'empty'],
   ['enemy',1,7,800,'immune'],['ally',0,7,740,'lethal'],['enemy',0,7,740,'barrier'],
   ['ally',2,7,800,'shield'],['enemy',2,4,800,'gone']);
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
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,mode!=='gone',key+' native blocked cast');
   assert.equal(pre.atlas,changed?1:0);
   const shots=record&&mode==='preview'&&(!process.env.CAPTURE||new RegExp(process.env.CAPTURE).test(key))?(process.env.QUICK?[3,6,7,9,12,14,17,21,28,36]:Array.from({length:29},(_,i)=>i)):[];
   if(shots.length)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots,39]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==39)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
    if(process.env.LOSS&&stop===9){
     assert.ok(await p.evaluate(()=>dotQA.lose()));
     await p.waitForFunction(()=>dotQA.contextGone());
    }
    if(process.env.LOSS&&stop===14){
     await p.evaluate(()=>dotQA.restore());
     await p.waitForFunction(()=>dotQA.contextRestored());
    }
   }
   assert.equal(tr.at(-1).errors,0);
   const end=tr.at(-1),imp=tr.find(r=>r.hits),initial=[700,mode==='lethal'?5:700,700,700,700,700];
   assert.equal(pre.base,10,key); assert.ok(Math.abs(pre.dist-(lv===7?.3:.2))<1e-9,key);
   for(const j of [2,3,4])assert.equal(end.hp[j],700,key);
   if(mode==='gone'||mode==='empty'){
    assert.ok(tr.every(r=>r.crest.length===0&&r.hp.every((h,i)=>h===initial[i])),key);
    assert.equal(!!imp,mode==='empty',key);
   }else{
    assert.ok(tr.some(r=>r.onset.length>0),key+' original impact');
    const dir=team==='ally'?1:-1;
    const moved=imp.state.map((_,i)=>imp.pushes.some(r=>r[0]===i+1&&Math.abs(r[2]-r[1])>1e-6));
    assert.deepEqual(moved,[true,mode!=='lethal'&&mode!=='barrier',false,false,false,true],JSON.stringify({key,moved}));
    for(const [i,from,to,d,t] of imp.pushes)if(moved[i-1])assert.ok(t===team&&d===pre.dist&&Math.abs(to-from-pre.dist*dir)<1e-7,JSON.stringify({key,i,from,to,d,t}));
    assert.equal(imp.hp[1]===initial[1],mode==='immune'||mode==='shield',key+' HP');
    if(mode==='shield')assert.ok(imp.absorb[1]<300,key);
    assert.deepEqual(imp.marks.map(x=>x>imp.now),[lv>=4,lv>=4&&mode!=='lethal',false,false,false,lv>=4],key+' native stun');
    for(const [idx,r] of tr.entries())if(r.render){
     const n=r.now<imp.now||r.now-imp.now>=.49||(process.env.LOSS&&idx>9&&idx<=14)?0:1;
     assert.equal(r.crest.length,changed&&!process.env.BROKEN?n:0,JSON.stringify({key,n,now:r.now,crest:r.crest}));
     for(const [vertices,w,h,x,y,ww,hh] of r.crest){
      const ratio=low?.60:.90;
      assert.deepEqual([vertices,w,h,x,y,ww,hh],[low?1764:3600,Math.round(width*ratio),Math.round(360*ratio),0,0,width,360],key);
     }
    }
   }
   rows.push({key,pre,tr});fs.writeFileSync(path.join(out,'partial.json'),JSON.stringify({low,rows}));console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
