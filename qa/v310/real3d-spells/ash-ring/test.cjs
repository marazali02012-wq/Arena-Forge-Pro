'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};

 let g,mesh,base,layer,atlas,flights,failCount;
 const source=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const tex=k=>{let x=source[k]?.src;return x?.[0]==='@'?source[x.slice(1)].src:x;};
 const zoneTex=tex('afnew_ru_wall'),meteorTex=tex('afnew_ru_lava');
 if(typeof afV310AshDraw==='function'){
  const orig=afV310AshDraw;
  afV310AshDraw=function(z,x,y,r,now){
   const ok=orig(z,x,y,r,now);
   if(g&&ok){const m=afV310AshMeshes.get(afV310RealSpellSurface);mesh.push([z.lane,z.x,x,y,r,now-z.t0,z.until-now,m.rock.count,m.fire.count,m.chips.count]);}
   return ok;
  };
 }
 const image=ctx.drawImage,stroke=ctx.setLineDash,drawGame=draw;
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){
   if(g.fault==='copy'){failCount++;throw Error('injected copy');}
   layer++;
  }else if(g&&a[0]?.src===zoneTex)atlas++;
  else if(g&&a[0]?.src===meteorTex&&a.length===9&&a[1]<2*a[3])flights++;
  return image.apply(this,a);
 };
 ctx.setLineDash=function(v){if(g&&v[0]===6&&v[1]===5)base++;return stroke.apply(this,arguments);};
 draw=function(...a){if(!g||g.render)return drawGame(...a);};
 function unit(uid,team,lane,x,hp){
  const type='af37_kilicli_asker',h=heroStats(type);
  return {uid,team,heroType:type,lane,x,hp,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,
   attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:10,showLabelUntil:0,
   facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 return {
  layoutWidth(){resize(true);return W;},
  start(){
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();
  },
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady;},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const foe=team==='ally'?'enemy':'ally';
   const make=(t,id)=>af332MakeSide(t,id==='al_blades'?'alayna':'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});
   const side=make(team,mode==='other'?'al_blades':'ru_wall'),other=make(foe,mode==='meteor'?'ru_lava':'ru_wall');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const dir=team==='ally'?1:-1,x=mode==='edge'?(team==='ally'?.83:.17):.50;
   const at=(z)=>x+dir*z;
   const main=unit(1,foe,lane,at(.015),700),near=unit(2,foe,lane,at(.117),700),
     far=unit(3,foe,lane,at(-.123),700),cross=unit(4,foe,(lane+2)%3,at(.015),700),
     friend=unit(5,team,lane,at(-.064),700),mix=unit(6,team,(lane+1)%3,at(0),700);
   if(mode==='immune')main.immuneUntil=25;
   if(mode==='shield'){main.absorb=500;main.absorbUntil=25;}
   if(mode==='lethal')main.hp=2;
   const tracked=[main,near,far,cross,friend,mix];
   units=mode==='empty'?[far,cross,friend]:tracked.slice(0,mode==='double'||mode==='meteor'?6:5);
   side.abil[0].cd=other.abil[0].cd=0;
   const errors=window.__arenaForgeTickErrors||0,cast=af327Cast(0,lane,x,side);
   g={team,lane,mode,x,side,other,tracked,errors,i:0,render:true};
   mesh=[];base=layer=atlas=flights=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310AshDraw==='function',spellMul:af327SpellMul(side.type,0,side)*af332Mods(side).dmg,spell:side.abil[0].sp.id};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=31||i%15===0||[149,150,151,156,157,158,224,225,226,231,232,233,234,235].includes(i);
   mesh=[];base=layer=atlas=flights=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if((g.mode==='double'||g.mode==='meteor')&&i===22)af327Cast(0,(g.lane+1)%3,g.x,g.other);
   tick(last+40);stop();
   const zones=[af327S,af327E].flatMap(s=>s.zones.map(z=>[s.team,z.lane,z.x,z.r,z.t0,z.until,z.dps,z.tick,z.acc,z.kind]));
   return {now:elapsed,render:g.render,mesh,base,layer,atlas,flights,failCount,zones,hp:g.tracked.map(u=>u.hp),absorb:g.tracked.map(u=>u.absorb||0),
    state:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0,u.stunUntil||0,u.slowUntil||0,Object.entries(u.dots).map(([k,v])=>[k,{...v}])]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],
    portal:[allySharedHP,enemySharedHP],casts:[af327S.casts,af327E.casts],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,full,lastOnly){return Array.from({length:n},(_,i)=>this.step(full||(lastOnly&&i===n-1)));},
  frame(){return ctx.canvas.toDataURL('image/png').split(',')[1];},
  lose(){this.ref=afV310RealSpellSurface;this.ext=this.ref.gl.getExtension('WEBGL_lose_context');if(!this.ext)return false;this.ext.loseContext();return true;},
  gone(){return !!this.ref?.lost();},
  restore(){this.ext.restoreContext();},
  restored(){return afV310RealSpellSurface===undefined;},
  copyFail(){g.fault='copy';}
 };
})();
`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const page=src.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  p.setDefaultTimeout(120000);
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  if(process.env.NOGL==='1')await p.addInitScript(()=>{const real=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(type,...r){return /^webgl/.test(type)?null:real.call(this,type,...r);};});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());

  const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
  cases.push(['ally',1,7,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,740,'other'],['ally',1,4,800,'double'],
    ['enemy',0,7,740,'empty'],['enemy',2,4,800,'shield'],['ally',0,4,740,'lethal'],['enemy',2,7,800,'edge'],
    ['ally',1,7,740,'meteor'],['enemy',1,7,800,'immune']);
  cases.sort((a,b)=>a[3]-b[3]);const rows=[];
  for(const [team,lane,lv,width,mode] of cases){
   const key=[team,lane,lv,width,mode].join('-');
   if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
   await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.ok(pre.cast);
   assert.equal(pre.real,changed);
   let n=process.env.QUICK?48:272;
   const shots=process.env.MOVIE==='1'&&mode==='preview'?[0,2,4,6,7,8,9,10,12,14,16,18,20,22,24,27,30,34,39,44,49,56,63,71,80,91,104,115,128,145,159,174,190,202,212,221,225,228,230,232,234,236,240,250]:[];
   const LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
   const stops=new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[12,18,27]:[]),...(FAIL?[25,26]:[])]);
   let trace=[],idx=0;
   for(const i of [...stops].sort((a,b)=>a-b)){
    trace.push(...await p.evaluate(([d,full,shot])=>dotQA.steps(d,full,shot),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
    if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
    if(LOSS&&i===12){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
    if(LOSS&&i===18){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
    if(FAIL&&i===25)await p.evaluate(()=>dotQA.copyFail());
   }
   assert.ok(trace.every(r=>!r.errors&&r.layer<=1),key);
   const live=trace.find(r=>r.zones.some(z=>z[0]===team));
   assert.ok(live,key+' native zone missing');
   const first=live.zones.find(z=>z[0]===team),last=trace.at(-1);
   if(mode!=='other'){
    assert.equal(first[3],.12,key);assert.ok(Math.abs(first[6]-(lv===1?12:17)*pre.spellMul)<1e-8,key+' DPS multiplier');
    assert.ok(Math.abs(first[5]-first[4]-(lv===7?9:6))<1e-8,key);
    assert.equal(last.hp[2],700,key+' outside');assert.equal(last.hp[3],700,key+' other lane');
    assert.equal(last.hp[4],700,key+' friend');assert.deepEqual(last.portal,trace[0].portal,key+' portals');
    if(mode!=='empty')assert.ok(last.hp[1]<700,key+' inside edge');
    if(!['empty','immune','shield'].includes(mode))assert.ok(last.hp[0]<700,key+' center');
    if(['empty','immune','shield'].includes(mode))assert.equal(last.hp[0],700,key+' spared or absorbed');
    if(mode==='lethal')assert.equal(last.hp[0],0,key+' lethal');
    if(!process.env.QUICK)assert.equal(last.zones.length,0,key+' expiry');
   }
   for(const [i,r] of trace.entries())if(r.render){
    const z=r.zones.length,expected=changed&&mode!=='other'&&!process.env.NOGL&&!(LOSS&&i>12&&i<=18)&&!(FAIL&&i>26)?z:0;
    assert.equal(r.mesh.length,expected,JSON.stringify({key,i,now:r.now,z:r.zones,expect:expected,mesh:r.mesh}));
    if(mode!=='meteor'&&r.mesh.length&&!FAIL)assert.equal(r.layer,1,key+' mesh composite');
    assert.equal(r.base,z-(FAIL&&i===26?0:r.mesh.length),JSON.stringify({key,i,z,old:r.base,mesh:r.mesh}));
    for(const m of r.mesh){assert.ok(Math.abs(m[4]-.12*width*.84)<1e-7&&m[5]>=0&&m[6]>0&&m[7]>140&&m[8]>140,key+' actual mesh geometry');}
   }
   if(FAIL){const f=trace[26];assert.equal(f.failCount,1);assert.ok(f.flights>=1&&f.base>=1&&f.mesh.length===1&&!f.layer);}
   rows.push({key,pre,trace});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
   console.log(key,JSON.stringify({hp:last.hp,z:first,meshes:trace.reduce((s,x)=>s+x.mesh.length,0),atlas:trace.reduce((s,x)=>s+x.atlas,0)}));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
