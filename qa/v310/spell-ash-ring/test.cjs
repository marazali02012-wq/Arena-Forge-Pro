'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,n,dashes,onset,geom;
 const paint=ctx.drawImage,dash=ctx.setLineDash,real=draw;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&typeof afV310WallAtlas!=='undefined'&&a[0]===afV310WallAtlas){n++;geom.push([a[1],...a.slice(-4),this.globalAlpha]);}
  else if(g&&typeof a[0]?.src==='string'&&a[0].src.startsWith('data:image/webp;base64,UklGRgaRAABXRUJQVlA4WAoAAAAQAAAA/wMAfwAAQUxQSHk3AAARf6agbRtmHX/Y'))onset++;
  return paint.apply(this,a);
 };
 ctx.setLineDash=function(a){if(g&&a.length===2&&a[0]===6&&a[1]===5)dashes++;return dash.call(this,a);};
 function unit(uid,team,lane,x){
  const type='af37_kilicli_asker',h=heroStats(type);
  return {uid,team,heroType:type,lane,x,hp:700,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,
   attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:elapsed,showLabelUntil:0,
   facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310WallAtlas==='undefined'||afV310WallAtlas.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const make=(t,eagle)=>{const id=eagle?'al_blades':'ru_wall';return af332MakeSide(t,eagle?'alayna':'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});};
   const foe=team==='ally'?'enemy':'ally',side=make(team,mode==='regression'),other=make(foe,mode==='mixed');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const x=mode==='edge'?(team==='ally'?.03:.97):.50,dir=x<=.5?1:-1;
   const t=unit(1,foe,lane,x+dir*.025),far=unit(2,foe,lane,x+dir*.125),otherLane=unit(3,foe,(lane+2)%3,x+.025),
    mover=unit(4,foe,lane,x+dir*.135),friend=unit(5,team,lane,x-dir*.026),border=unit(6,foe,lane,x+dir*.118),
    second=unit(7,team,(lane+1)%3,.5),tracked=[t,far,otherLane,mover,friend,border,second];
   units=tracked.slice(0,['dual','mixed'].includes(mode)?7:6);
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,x,side);
   g={team,lane,mode,x,dir,side,other,mover,tracked,errors,idx:0};
   draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof afV310WallAtlas==='undefined'?0:afV310WallAtlas.naturalWidth};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||i<28||i%8===0||[37,38,73,74,75,76,156,157,158,159,160,161,162,231,232,233,234,235,236,237,238].includes(i);
   n=dashes=onset=0;geom=[];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   g.mover.x=g.x+g.dir*(elapsed>=11.5&&elapsed<13?.07:.135);
   if(['dual','mixed'].includes(g.mode)&&elapsed>=12&&!g.other.casts)af327Cast(0,(g.lane+1)%3,.5,g.other);
   tick(last+40);stop();
   const zs=[...af327S.zones,...af327E.zones].map(z=>[z.lane,z.x,z.r,z.t0,z.until,z.dps,z.acc,z.tick,z.kind]);
   return {now:elapsed,zs,render:g.draw,stamps:n,dashes,onset,geom,hp:g.tracked.map(u=>u.hp),
    state:g.tracked.map(u=>[u.x,u.slowUntil||0,u.vulnUntil||0]),portal:[allySharedHP,enemySharedHP],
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
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());
  const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
  cases.push(['ally',1,4,800,'dual'],['enemy',0,7,740,'mixed'],['ally',2,4,740,'edge'],['enemy',0,1,800,'edge'],['ally',1,7,740,'regression']);
  const rows=[];
  for(const [team,lane,lv,width,mode] of cases){
   const key=[team,lane,lv,width,mode].join('-');
   if(process.env.ONLY&&!key.startsWith(process.env.ONLY))continue;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.ok(pre.cast);
   assert.equal(pre.atlas,changed&&!process.env.BROKEN?1680:0);
   const shots=record&&(mode==='dual'||key==='ally-1-4-740-plain')?[6,12,29,40,62,148,157,158,162,234]:[];
   if(shots.length)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots,255]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==255)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
   }
   assert.equal(tr.at(-1).errors,0);
   assert.ok(tr.some(r=>r.zs.length)&&tr.at(-1).zs.length===0);
   if(mode!=='regression'){
    const f=tr.find(r=>r.zs.some(z=>z[2]===.12)),z=f.zs.find(z=>z[2]===.12);
    assert.ok(Math.abs(z[4]-z[3]-(lv===7?9:6))<1e-8);
    assert.equal(z[5],(lv===1?12:17)*(1+.08*(lv-1)));
    const hp=tr.at(-1).hp;
    assert.ok(hp[0]<700&&hp[5]<700&&hp[3]<700&&hp[3]>hp[0]);
    assert.equal(hp[1],700);assert.equal(hp[2],700);assert.equal(hp[4],700);
    assert.equal(tr[35].hp[3],700);assert.equal(hp[3],tr[90].hp[3]);
   }
   for(const r of tr){
    if(r.render){
     const wall=r.zs.filter(z=>z[2]===.12).length;
     assert.equal(r.stamps,changed&&!process.env.BROKEN?wall:0,JSON.stringify({key,r}));
     assert.equal(r.dashes,changed&&!process.env.BROKEN?r.zs.length-wall:r.zs.length,JSON.stringify({key,r}));
    }
    assert.deepEqual(r.portal,tr[0].portal);
   }
   rows.push({key,pre,tr});console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
