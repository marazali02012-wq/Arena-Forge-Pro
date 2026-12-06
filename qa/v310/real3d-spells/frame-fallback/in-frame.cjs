'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,crest,onset,flight,wave,layer,aim,mSrc,wSrc,inject,drawCalls=0,shots2=0,syntheticLost=false;
 if(typeof afV310RealMeteor==='function'){
  const old=afV310RealMeteor;
  afV310RealMeteor=function(f,n,pre){const ok=old(f,n,pre);if(g&&ok){const m=afV310RealMeteorMeshes.get(afV310RealSpellSurface);crest.push([pre?'fall':'impact',f.ev.x,f.ev.lane,m.rock.count,m.tail.count,m.impact.count]);}
   return ok;};
 }
 const paint=ctx.drawImage,real=draw,ring=af327Ring;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&afV310RealSpellSurface&&a[0]===afV310RealSpellSurface.canvas){
   if(inject==='copy')throw Error('injected Canvas composite exception');
   layer++;
  }
  else if(g&&mSrc&&a[0]?.src===mSrc){
   if(a.length===9&&a[1]>=2*a[3])onset.push([a[1],...a.slice(-4),this.globalAlpha]);else flight++;
  }else if(g&&wSrc&&a[0]?.src===wSrc)wave++;
  return paint.apply(this,a);
 };
 af327Ring=function(...a){if(g&&a[6]===1.5&&Math.abs(a[3]-a[2]*.26)<1e-8)aim.push(a);return ring(...a);};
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
   const src=k=>{let f=ss[k]?.src;if(f?.[0]==='@')f=ss[f.slice(1)].src;return f;};
   mSrc=src('afnew_ru_lava');wSrc=src('afnew_ru_wave');
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310MeteorAtlas==='undefined'||afV310MeteorAtlas.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const make=(t,other=false)=>{const id=other?'ru_wave':'ru_lava';return af332MakeSide(t,'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});};
   const foe=team==='ally'?'enemy':'ally',side=make(team,mode==='other'),other=make(foe);
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const dir=team==='ally'?1:-1,x=mode==='edge'?(team==='ally'?.84:.16):mode==='other'?(team==='ally'?.16:.84):.50;
   const t=unit(1,foe,lane,x),near=unit(2,foe,lane,x-dir*.087),cross=unit(3,foe,(lane+2)%3,x),
    rim=unit(4,foe,lane,x+dir*.145),friend=unit(5,team,lane,x-dir*.047),
    far=unit(6,foe,lane,x-dir*.28),adj=unit(7,foe,lane,x+dir*.064),dual=unit(8,team,(lane+1)%3,.5);
   if(mode==='edge')rim.x=x-dir*.145;
   if(mode==='other')far.x=x+dir*.54;
   if(mode==='lethal')adj.hp=1;
   if(mode==='immune')adj.immuneUntil=15;
   if(mode==='shield'){adj.absorb=350;adj.absorbUntil=15;}
   const tracked=[t,near,cross,rim,friend,far,adj,dual];units=mode==='empty'?[cross,friend,far]:tracked.slice(0,mode==='dual'?8:7);
   const power=5*af327SpellMul(side.type,0,side)*af332Mods(side).dmg;
   if(mode==='mixed'){
    af327AddDot(t,power+10,8,'burn',team,'qa-older-stronger');
    af327AddDot(near,power,2,'burn',team,'qa-older-equal');
    af327AddDot(adj,power-1,5,'burn',team,'qa-older-weaker');
   }
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,x,side);
   g={team,lane,mode,side,other,tracked,power,errors,idx:0};
   crest=[];onset=[];aim=[];flight=wave=layer=0;draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof afV310RealMeteor==='function'?1:0};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||i<29||[31,34,38,39,47,49,50,72,87,88,89,90,91,100,106,113,114,115].includes(i);
   crest=[];onset=[];aim=[];flight=wave=layer=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===2)af327Cast(0,(g.lane+1)%3,.5,g.other);
   if(g.mode==='mixed'&&i===50)af327AddDot(g.tracked[6],g.power+17,3,'burn',g.team,'qa-later-stronger');
   if(g.mode==='extend'&&i===40)af327AddDot(g.tracked[0],g.power,5,'burn',g.team,'qa-equal-extension');
   tick(last+40);stop();
   const marks=g.tracked.map(u=>{const d=u.dots.burn;return d?[d.dps,d.until,d.acc,d.tick,d.key??null,d.team]:null});
   const vis=g.tracked.map(u=>u._vis?[u._vis.x,u._vis.y,u._vis.top,u._vis.px]:null);
   return {drawCalls,shots2,syntheticLost,now:elapsed,marks,render:g.draw,crest,flight,layer,wave,onset,aim,hp:g.tracked.map(u=>u.hp),absorb:g.tracked.map(u=>u.absorb||0),vis,
    state:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0]),portal:[allySharedHP,enemySharedHP],portalDamage:[af327S.portalDmg,af327E.portalDmg],
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],
    casts:[af327S.casts,af327E.casts],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,full){return Array.from({length:n},()=>this.step(full));},
  trigger(kind,at){
   const layer=afV310RealSpellSurface,gl=layer.gl,draw=gl.drawArrays;
   shots2=0;inject=kind;drawCalls=0;syntheticLost=false;
   gl.drawArrays=function(...a){
    if(inject&&++drawCalls===at){
     shots2++;
     if(kind==='throw')throw Error('injected WebGL exception');
     if(kind==='context'){const ext=gl.getExtension('WEBGL_lose_context');if(!ext)throw Error('no loss extension');ext.loseContext();syntheticLost=gl.isContextLost();}
    }
    return draw.apply(this,a);
   };
  },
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

  const pre=await p.evaluate(()=>dotQA.setup('ally',1,7,'dual'));assert.ok(pre.cast);assert.equal(pre.low,low);
  const init=await p.evaluate(()=>dotQA.steps(3,true));
  const kind=process.env.INJECT;
  if(kind)await p.evaluate(([k,at])=>dotQA.trigger(k,at),[kind,Number(process.env.AT||3)]);
  const frame=await p.evaluate(()=>dotQA.step(true));
  fs.writeFileSync(path.join(out,'frame.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  assert.equal(frame.errors,0);
  assert.equal(frame.aim.length,2);
  if(kind&&kind!=='copy')assert.equal(frame.shots2,1);
  if(kind==='context')assert.equal(frame.syntheticLost,true);
  if(!kind){assert.equal(frame.crest.length,2);assert.equal(frame.layer,1);assert.equal(frame.flight,0);}
  else {assert.equal(frame.layer,0);assert.equal(frame.flight,process.env.FIX==='1'?2:kind==='throw'?1:0);}
  assert.deepEqual(errors,[]);
  const after=await p.evaluate(()=>dotQA.steps(115,false));assert.ok(after.at(-1).hp[0]<700&&after.at(-1).hp[7]<700);
  fs.writeFileSync(path.join(out,'row.json'),JSON.stringify({init,frame,after}));
  console.log(JSON.stringify({kind:kind||'normal',low,flight:frame.flight,layer:frame.layer,aim:frame.aim.length,shots2:frame.shots2,syntheticLost:frame.syntheticLost}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
