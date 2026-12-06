'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.stunQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,plain=0,faces=0,freeze=0,stars=0,tri=0;
 const fill=ctx.fill,paint=ctx.drawImage;
 const colors=new Set(['#fcdf85','#bf843e','#fff2b9']);
 ctx.fill=function(...a){if(g&&this.fillStyle==='#fff3a6')plain++;if(g&&this.fillStyle==='#ffe066'&&Math.abs(this.globalAlpha-.95)<.0001)stars++;if(g&&['#eeceff','#b48ce0','#653782','#8e5cc6'].includes(this.fillStyle))tri++;if(g&&colors.has(this.fillStyle))faces++;return fill.apply(this,a);};
 ctx.drawImage=function(...a){if(g&&typeof afFreezeCrystals!=='undefined'&&a[0]===afFreezeCrystals)freeze++;return paint.apply(this,a);};
 function unit(uid,team,lane,x){const heroType='af37_kilicli_asker',h=heroStats(heroType);
   return {uid,team,heroType,lane,x,hp:500,maxHp:500,level:1,isHero:false,isRoster:true,speed:0,cd:1e5,attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,_af285R:Infinity};}
 const status=u=>[u.uid,u.team,u.lane,u.hp,u.x,u.stunUntil||0,u.frozenUntil||0,u.vulnUntil||0,u.vuln||0,u._af285Dizzy||0];
 const left=(u,t)=>u.hp>0 && u.vulnUntil>t && u.vuln>0;
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x310273;let seed=0x310273;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const foe=team==='ally'?'enemy':'ally',dir=team==='ally'?1:-1;
   const stun=mode==='bolt',isFreeze=['freeze','late','dual','absent'].includes(mode),hero=stun?'valen':'noella',spell=stun?'va_bolt':'no_seal';
   const side=af332MakeSide(team,hero,70,null,[spell],{[spell]:1});
   const other=af332MakeSide(foe,hero,70,null,[spell],{[spell]:1});
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;
   side.think=other.think=1e5;side.abil[0].cd=0;other.abil[0].cd=1e5;
   if(af332B)for(const k of ['ally','enemy'])Object.assign(af332B[k]||{},{spellMul:1,spellDmg:0,support:0,ccDur:0,portalRegen:0});
   const a=unit(1,team,lane,.5-dir*.043),t=unit(2,foe,lane,.5+dir*.007),decoy=unit(4,foe,(lane+1)%3,.5+dir*.03);
   if(['hammer','late','dual','blocked','dead'].includes(mode)){
     a.heroType=mode==='late'?'af37_tas_devi':'af37_cuce_savasci';a._af285R=elapsed+(mode==='late'?1.98:mode==='dual'?.15:.3);
   }
   if(mode==='blocked')t.immuneUntil=elapsed+5;
   if(mode==='dead'){t.hp=1;}
   units=mode==='absent'?[a,decoy]:[a,t,decoy];
   g={a,t,decoy,mode,side,errors:window.__arenaForgeTickErrors||0};draw(.016);last=performance.now();lastPresentedFrame=last;
   const cast=(stun||isFreeze)?af327Cast(0,lane,t.x,side):false;
   return {cast,reason:cast?'':af327CastWhy(0,lane,side),mode,lane,low:LOW_POWER_DEVICE,init:units.map(status)};
  },
  attack(w){
   const t=w==='other'?g.decoy:g.t;
   const hp=t.hp, d=af327DealDamage(t,40,{source:g.a,team:g.a.team,key:'QA',kind:'spell'});
   return {hp,loss:d,after:t.hp,active:left(t,elapsed)};
  },
  advance(){
    plain=faces=freeze=stars=tri=0;enemyClock=0;eventClock=0;tick(last+40);stop();
    return {t:elapsed,decoy:status(g.decoy),targets:units.map(status),active:units.filter(u=>u.hp>0&&u.stunUntil>elapsed).map(u=>u.uid),
      iced:units.filter(u=>u.hp>0&&u.frozenUntil>elapsed).map(u=>u.uid),
      ownstars:units.filter(u=>u.hp>0&&u.stunUntil>elapsed&&u._af285Dizzy>elapsed).map(u=>u.uid),
      plain,faces,freeze,stars,tri,errors:(window.__arenaForgeTickErrors||0)-g.errors,
      pv:[allySharedHP,enemySharedHP]};
  },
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
  await p.waitForFunction(()=>window.afp309BootReady&&window.stunQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>stunQA.start());await p.waitForFunction(()=>stunQA.ready());
  const rows=[],cases=['bolt','freeze','hammer','dual','late','blocked','dead','absent'];
  for(const team of ['ally','enemy'])for(const [i,mode] of cases.entries()){
   if(process.env.ONLY&&!(team==='ally'&&mode===process.env.ONLY))continue;
   const lane=(i+(team==='enemy'?1:0))%3,width=lane===2?800:740;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>stunQA.setup(...a),[team,lane,1,mode]);assert.equal(pre.low,low);
   assert.equal(pre.cast,['bolt','freeze','late','dual'].includes(mode));
   const tr=[],movie=record&&(['bolt','freeze'].includes(mode)||(team==='ally'&&mode==='late'));
   if(movie){
     const dst=path.join(out,team+'-'+mode);fs.mkdirSync(dst,{recursive:true});
     for(let f=0;f<95;f++){
      tr.push(await p.evaluate(()=>stunQA.advance()));
      if(f%2===0){
       const js=await p.evaluate(()=>stunQA.frame());
       fs.writeFileSync(path.join(dst,String(f).padStart(3,'0')+'.jpg'),Buffer.from(js,'base64'));
      }
     }
   }else tr.push(...await p.evaluate(n=>stunQA.steps(n),95));
   const n=tr.filter(f=>f.active.length>0).length,afterIce=mode==='late'?tr.findIndex((v,i)=>i>20&&v.iced.length===0&&v.active.length>0):-1;
   const old=tr.filter(f=>f.plain>0).length,faces=tr.filter(f=>f.faces>0).length,special=tr.filter(f=>f.stars>0).length;
   console.log(team,mode, 'stun',n,'prev',old,'new',faces,'M09',special,'afterIce',afterIce,'hp',tr.at(-1).targets);
   if(!process.env.DEBUG){
    for(const f of tr){
      const need=f.active.filter(id=>!(f.iced.includes(id)||f.ownstars.includes(id))).length;
      assert.equal(f.plain,changed?0:3*f.active.length,JSON.stringify({team,mode,f}));
      assert.equal(f.faces,changed?need*(low?6:9):0,JSON.stringify({team,mode,f}));
      assert.equal(f.errors,0);
    }
    if(mode==='bolt')assert.ok(n>0&&tr.every(f=>!f.iced.length));
    if(mode==='hammer')assert.ok(n>0&&special>0);
    if(mode==='dual')assert.ok(tr.some(f=>f.iced.length&&f.ownstars.length));
    if(mode==='late')assert.ok(afterIce>=0);
    if(mode==='blocked'||mode==='dead'||mode==='absent')assert.equal(n,0);
    assert.ok(tr.every(f=>f.decoy[5]===0&&f.decoy[3]===500));
   }
   rows.push({team,lane,width,mode,pre,trace:tr});
   fs.writeFileSync(path.join(out,'matrix.json'),JSON.stringify(rows));
  }
  assert.deepEqual(errors,[]);console.log('SCENARIOS',rows.length,'STEPS',rows.reduce((n,r)=>n+r.trace.length,0));
 }finally{await b?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
