'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,orange=0,green=0,atlas=0,m46=0,loc=[],fallback=false,heal=null;
 const fill=ctx.fill,paint=ctx.drawImage,glow=af327Glow;
 ctx.fill=function(...args){
   if(g&&['#6da644','#9ac853'].includes(this.fillStyle))m46++;
   return fill.apply(this,args);
 };
 ctx.drawImage=function(...args){
   if(g&&typeof afV310CinderAtlas!=='undefined'&&args[0]===afV310CinderAtlas){
    atlas++;const t=this.getTransform();loc.push([t.e/ctx.canvas.width,t.f/ctx.canvas.height,args[1],this.globalAlpha]);
   }
   return paint.apply(this,args);
 };
 af327Glow=function(...args){
   if(g&&args[2]===3.2&&args[4]===.75){
    if(args[3]==='#ff9b46')orange++;
    if(args[3]==='#9cff6a')green++;
   }
   return glow.apply(this,args);
 };
 function unit(uid,team,lane,x,type='af37_kilicli_asker'){
   const h=heroStats(type);
   return {uid,team,heroType:type,lane,x,hp:500,maxHp:600,level:1,isHero:false,isRoster:true,speed:0,cd:1e5,
    attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:elapsed,showLabelUntil:0,
    facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 function marks(u){
   let b=u.dots?.burn,p=u.dots?.poison;
   const m=afM46Poison.get(u),vis=!!u._vis&&u.hp>0;
   return [u.uid,u.team,u.lane,u.x,u.hp,b?.until||0,b?.dps||0,b?.acc||0,p?.until||0,p?.dps||0,p?.acc||0,
    !!(m?.dot===p&&p&&p.source===m.u),u.absorb||0,vis,!!u._afBattleGhost];
 }
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310CinderAtlas==='undefined'||afV310CinderAtlas.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x310276;let seed=0x310276;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const foe=team==='ally'?'enemy':'ally',dir=team==='ally'?1:-1;
   const side=af332MakeSide(team,'ruul',70,null,['ru_lava'],{ru_lava:lv}), other=af332MakeSide(foe,'ruul',70,null,['ru_lava'],{ru_lava:1});
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;
   side.think=other.think=1e5;side.abil[0].cd=0;other.abil[0].cd=1e5;
   if(af332B)for(const k of ['ally','enemy'])Object.assign(af332B[k]||{},{spellMul:1,spellDmg:0,support:0,ccDur:0,portalRegen:0});
   const hasPoison=!['burn','novice','alone'].includes(mode),hasBurn=mode!=='poison',
         a=unit(1,team,lane,.5-dir*.10,hasPoison?'af37_zehirci':undefined),t=unit(2,foe,lane,.5+dir*.02),decoy=unit(4,foe,(lane+1)%3,.5+dir*.04);
   if(hasPoison)a._af285R=elapsed+.20;
   if(mode==='dead')t.hp=1;
   if(mode==='shield'){t.absorb=250;t.absorbUntil=elapsed+4;}
   if(mode==='immune')t.immuneUntil=elapsed+5;
   units=mode==='alone'?[a,decoy]:[a,t,decoy];
   g={a,t,decoy,side,mode,errors:window.__arenaForgeTickErrors||0};heal=null;draw(.016);last=performance.now();lastPresentedFrame=last;
   const cast=hasBurn?af327Cast(0,lane,t.x,side):false;
   return {cast,mode,lane,low:LOW_POWER_DEVICE,atlas:typeof afV310CinderAtlas!=='undefined'?afV310CinderAtlas.naturalWidth:0,init:units.map(marks)};
  },
  advance(){
    orange=green=atlas=m46=0;loc=[];heal=null;enemyClock=0;eventClock=0;
    Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0}); // Hold wall-clock adaptive quality constant only in this paired fixture.
    // A direct call to the actual heal API inspects M46 suppression/cleanse independently of healer AI.
    if(g.mode==='cleanse'&&elapsed>=11.8&&!g.cleared&&g.t.dots.poison){
      g.cleared=true;
      const a=af327HealUnit(g.t,20,g.t,true);
      const b=af327HealUnit(g.t,80,g.decoy,true);
      heal=[a,b,!!g.t.dots.poison,!!g.t.dots.burn];
    }
    tick(last+40);stop();
    return {now:elapsed,units:units.map(marks),t:marks(g.t),decoy:marks(g.decoy),heal,orange,green,atlas,m46,loc,
     pt:g.t._vis?[g.t._vis.x,g.t._vis.y,g.t._vis.top]:null,errors:(window.__arenaForgeTickErrors||0)-g.errors,pv:[allySharedHP,enemySharedHP]};
  },
  steps(n){return Array.from({length:n},()=>this.advance());},
  frame(){return ctx.canvas.toDataURL('image/jpeg',.91).split(',')[1];}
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
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());
  const rows=[],cases=['burn','poison','both','cleanse','shield','immune','dead','alone','novice'];
  for(const team of ['ally','enemy'])for(const [i,mode] of cases.entries()){
   if(process.env.ONLY&&!(team==='ally'&&process.env.ONLY.split(',').includes(mode)))continue;
   const lane=(i+(team==='enemy'?1:0))%3,width=lane===2?800:740;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,mode==='novice'?1:7,mode]);assert.equal(pre.low,low);
   assert.equal(pre.cast,mode!=='poison');assert.equal(pre.atlas,changed&&!process.env.BROKEN?480:0);
   const tr=[];
   if(record&&((team==='ally'&&['both','cleanse'].includes(mode))||(team==='enemy'&&mode==='both'))){
     const dst=path.join(out,team+'-'+mode);fs.mkdirSync(dst,{recursive:true});
     for(let f=0;f<115;f++){
      tr.push(await p.evaluate(()=>dotQA.advance()));
      if(f%2===0)fs.writeFileSync(path.join(dst,String(f/2).padStart(3,'0')+'.jpg'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
     }
   }else tr.push(...await p.evaluate(n=>dotQA.steps(n),115));
   const burn=tr.filter(f=>f.t[13]&&f.t[5]>f.now);
   const poison=tr.filter(f=>f.t[13]&&f.t[8]>f.now);
   const both=burn.filter(f=>poison.includes(f));
   const h=tr.find(f=>f.heal)?.heal;
   console.log(team,mode,'burn',burn.length,'poison',poison.length,'both',both.length,'M46',tr.filter(f=>f.m46).length,'hp',tr.at(-1).t[4], 'heal',h??null);
   if(!process.env.DEBUG){
    for(const f of tr){
     const b=burn.includes(f)?1:0,z=poison.includes(f)?1:0;
     const authored=changed&&!process.env.BROKEN;
     assert.equal(f.orange,authored?0:2*b,JSON.stringify({mode,f}));
     assert.equal(f.atlas,authored?b:0,JSON.stringify({mode,f}));
     assert.equal(f.green,changed&&z&&f.t[11]?0:2*z,JSON.stringify({mode,f}));
     assert.equal(f.errors,0);
     assert.ok(f.loc.every(v=>v[0]>=0&&v[0]<=1&&v[1]>=0&&v[1]<=1));
     assert.equal(f.decoy[4],500);assert.equal(f.decoy[5]+f.decoy[8],0);
    }
    if(['burn','both','cleanse','shield'].includes(mode))assert.ok(burn.length>60);
    if(['poison','both','cleanse','shield'].includes(mode))assert.ok(poison.length>10&&tr.some(f=>f.m46>0));
    if(['both','cleanse','shield'].includes(mode))assert.ok(both.length>0);
    if(['dead','alone','novice'].includes(mode))assert.equal(burn.length+poison.length,0);
    if(mode==='immune')assert.ok(poison.length===0&&tr.every(f=>f.t[4]===500));
    if(mode==='cleanse'){assert.ok(h&&h[0]===14&&h[1]===80&&!h[2]&&h[3],JSON.stringify(h));}
   }
   rows.push({team,lane,width,mode,pre,trace:tr});
   fs.writeFileSync(path.join(out,'matrix.json'),JSON.stringify(rows));
  }
  assert.deepEqual(errors,[]);console.log('SCENARIOS',rows.length,'STEPS',rows.reduce((n,r)=>n+r.trace.length,0));
 }finally{await b?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
