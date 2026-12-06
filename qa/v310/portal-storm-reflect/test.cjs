'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.portalReflectQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,stamps=[],attempts=[],paint=0,angles=[];
 const note=af334NoteSiege,damage=af327DealDamage,fill=ctx.fill;
 af334NoteSiege=function(side,lane,amount){if(g&&amount>0)stamps.push([elapsed,side.team,lane,amount]);return note.apply(this,arguments);};
 af327DealDamage=function(u,n,o){const d=damage.apply(this,arguments);if(g&&g.a===u&&o?.cmdSide===g.side)attempts.push([elapsed,n,d,u.lane,u.hp]);return d;};
 ctx.fill=function(...a){if(g&&['#fff1be','#e0b55d','#a9632f','#f5d58c'].includes(this.fillStyle)){paint++;angles.push(this.globalAlpha);}return fill.apply(this,a);};
 function unit(uid,team,lane,x){const heroType='af37_kilicli_asker',h=heroStats(heroType);
   return {uid,team,heroType,lane,x,hp:500,maxHp:500,level:1,isHero:false,isRoster:true,speed:0,cd:.05,attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,_af285R:Infinity};}
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x310265;let seed=0x310265;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const foe=team==='ally'?'enemy':'ally',x=team==='ally'?.062:.938;
   const side=af332MakeSide(team,'valen',70,null,['va_cyclone'],{va_cyclone:mode==='lv1'?1:mode==='all'?7:4});
   const other=af332MakeSide(foe,'valen',70,null,['va_cyclone'],{va_cyclone:1});
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;
   side.think=other.think=1e5;side.abil[0].cd=0;other.abil[0].cd=1e5;
   const al=(mode==='cross'||mode==='all')?(lane+1)%3:lane;
   const a=unit(1,foe,al,x), decoy=unit(2,foe,(al+1)%3,x);
   decoy.cd=1e5;
   if(mode==='immune')a.immuneUntil=99;
   if(mode==='absorb'){a.absorb=100;a.absorbUntil=99;}
   if(mode==='expire')a.cd=8.8;
   a.cd=Math.max(a.cd,mode==='bare'?.05:.7);
   units=mode==='idle'?[]:[a,decoy];g={a,decoy,mode,side,lane,errors:window.__arenaForgeTickErrors||0};
   stamps=[];attempts=[];draw(.016);last=performance.now();lastPresentedFrame=last;
   const cast=mode==='bare'?false:af327Cast(0,lane,team==='ally'?0:1,side);
   return {hp:[allySharedHP,enemySharedHP],cast,al,lane,low:LOW_POWER_DEVICE,attack:a.atk,scale:HEROIC_PORTAL_DAMAGE_SCALE};
  },
  advance(){paint=0;angles=[];enemyClock=0;eventClock=0;tick(last+40);stop();
   return {t:elapsed,portals:[allySharedHP,enemySharedHP],hp:g.a.hp,decoy:g.decoy.hp,absorb:g.a.absorb||0,
   fx:g.side.ps.map(k=>[k.until,k.pct]),attempts:attempts.slice(),stamps:stamps.slice(),paint,angles,errors:(window.__arenaForgeTickErrors||0)-g.errors};},
  steps(n){return Array.from({length:n},()=>this.advance());},
  frame(){return ctx.canvas.toDataURL('image/jpeg',.90).split(',')[1];}
 };
})();\n`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const page=src.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.portalReflectQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>portalReflectQA.start());await p.waitForFunction(()=>portalReflectQA.ready());
  const rows=[],cases=['reflect','lv1','bare','cross','immune','absorb','idle','all','expire'];
  for(const team of ['ally','enemy'])for(const [i,mode] of cases.entries()){
   if((process.env.FIRST==='1'&&!(team==='ally'&&mode==='reflect'))||(process.env.ONLY&&!(team==='ally'&&mode===process.env.ONLY)))continue;
   const lane=(i+(team==='enemy'?1:0))%3,width=lane===2?800:740;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>portalReflectQA.setup(...a),[team,lane,mode]);assert.equal(pre.low,low);
   assert.equal(pre.cast,mode!=='bare');
   const tr=[],count=mode==='expire'?260:58;
   if(record&&mode==='reflect'){
    const dst=path.join(out,team+'-reflect');fs.mkdirSync(dst,{recursive:true});
    for(let f=0;f<count;f++){
      tr.push(await p.evaluate(()=>portalReflectQA.advance()));
      const js=await p.evaluate(()=>portalReflectQA.frame());
      fs.writeFileSync(path.join(dst,String(f).padStart(3,'0')+'.jpg'),Buffer.from(js,'base64'));
    }
   }else tr.push(...await p.evaluate(n=>portalReflectQA.steps(n),count));
   const z=tr.at(-1),ap=z.attempts;
   const expected=['reflect','all'].includes(mode),pending=expected||mode==='immune'||mode==='absorb';
   if(!process.env.DEBUG){
    assert.equal(ap.length>0,pending,JSON.stringify({team,mode,pre,z}));
    assert.equal(ap.some(a=>a[2]>0),expected,JSON.stringify({team,mode,pre,z}));
    assert.equal(tr.some(f=>f.paint>0),expected&&changed);
    if(expected)assert.ok(z.hp<500);else assert.equal(z.hp,500);
    assert.equal(z.decoy,500);
    assert.ok(tr.every(f=>f.errors===0));
   }
   console.log(team,mode,'portal hits',JSON.stringify(z.stamps),'returns',JSON.stringify(z.attempts),'colors',Math.max(...tr.map(f=>f.paint)));
   rows.push({team,lane,width,mode,pre,trace:tr});
   fs.writeFileSync(path.join(out,'matrix.json'),JSON.stringify(rows));
  }
  assert.deepEqual(errors,[]);console.log('SCENARIOS',rows.length,'STEPS',rows.reduce((n,r)=>n+r.trace.length,0));
 }finally{await b?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
