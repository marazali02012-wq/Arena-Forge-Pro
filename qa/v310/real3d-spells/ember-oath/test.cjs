'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g, crest, generic, onset, onsetSrc, layers,windMarks;
 if(typeof afV310RealEmberDraw==='function'){
  const paintEmber=afV310RealEmberDraw;
  afV310RealEmberDraw=function(u,v,n){const ok=paintEmber(u,v,n);if(g&&ok)crest.push([u.uid,v.x,v.y,afV310RealEmberMeshes.get(afV310RealSpellSurface).vertices]);return ok;};
 }
 const paintWind=afV310RealWindDraw;
 afV310RealWindDraw=function(ev,n){const receipt=afV310RealSpellReceipts.get(ev);if(g&&receipt&&n-receipt.born<.49)windMarks++;return paintWind(ev,n);};
 const ring=af327Ring;
 af327Ring=function(...a){if(g&&a[4]==='#ffb347')generic.push(a.slice(0,4));return ring(...a);};
 const paint=ctx.drawImage,real=draw;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&afV310RealSpellSurface&&a[0]===afV310RealSpellSurface.canvas)layers++;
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
   onsetSrc=ss.afnew_ru_spirit?.src??ss.gold_runes?.src;if(onsetSrc?.[0]==='@')onsetSrc=ss[onsetSrc.slice(1)].src;
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady&&
   (typeof afV310MeteorAtlas==='undefined'||afV310MeteorAtlas.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const make=t=>{const w=mode==='wind'&&t!==team;return af332MakeSide(t,w?'valen':'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[w?'va_storm':'ru_spirit'],w?{va_storm:7}:{ru_spirit:lv});};
   const foe=team==='ally'?'enemy':'ally',side=make(team),other=make(foe),dir=team==='ally'?1:-1;
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const u=unit(1,team,lane,.47-dir*.08),v=unit(2,team,lane,.47-dir*.02), cross=unit(3,team,(lane+1)%3,.47),
     target=unit(4,foe,lane,.47+dir*.12),far=unit(5,foe,(lane+2)%3,.56),otherSide=unit(6,foe,lane,.62);
   const tracked=[u,v,cross,target,far,otherSide];units=(mode==='empty'?[cross,target,far,otherSide]:tracked).slice();
   if(mode==='motion'){u.speed=.025;u.cd=1.1;}
   if(mode==='wind'){u.x=.77;v.x=.85;target.x=.61;otherSide.x=.52;}
   if(mode==='strong'){u.buffUntil=24;u.buffDamage=1.8;u.buffPeriod=.75;u._af327BuffUntil=24;u._af327BuffColor='#7af';}
   if(mode==='death')v.hp=12;
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,.50,side);
   g={team,lane,lv,mode,side,other,tracked,errors,idx:0};
   crest=[];generic=[];onset=[];draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof afV310RealEmberDraw==='function'?1:0};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||[0,1,3,4,5,8,12,15,16,17,22,26,34,41,42,43,44,47,49,50,55,61,82,119,163,202,203,204,205,231,268,277,278,279,280,305].includes(i);
   crest=[];generic=[];onset=[];layers=0;windMarks=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if((g.mode==='dual'||g.mode==='wind')&&i===35)af327Cast(0,g.lane,.5,g.other);
   if(g.mode==='death'&&i===37)af327DealDamage(g.tracked[1],90,{team:g.other.team});
   if(g.mode==='overwrite'&&i===35){
    const side={...g.side,team:g.team},sp={id:'qa-other',c:'#91cfff',aim:'lane',ops:[{k:'buff',dmg:1.5,dur:3}]};
    af327Resolve({side,sp,mul:1,lane:g.lane,x:.5,hits:0,dealt:0,t1:elapsed});
   }
   tick(last+40);stop();
   return {now:elapsed,render:g.draw,crest,generic,onset,layers,windMarks,hp:g.tracked.map(u=>u.hp),marks:g.tracked.map(u=>[
      u.buffDamage||0,u.buffPeriod||0,u.buffUntil||0,u.hasteUntil||0,u._af327BuffUntil||0,u._af327BuffColor||'']),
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
  cases.push(['ally',1,4,740,'dual'],['enemy',0,7,740,'strong'],['ally',2,4,800,'death'],
   ['enemy',1,4,800,'overwrite'],['ally',0,7,740,'empty'],['ally',1,4,800,'motion'],['ally',1,7,740,'wind']);
  cases.sort((a,b)=>a[3]-b[3]);
  const rows=[];
  for(const [team,lane,lv,width,mode] of cases){
   const key=[team,lane,lv,width,mode].join('-');
   if(process.env.ONLY&&!key.startsWith(process.env.ONLY))continue;
   if(process.env.SELECT&&!new RegExp(process.env.SELECT).test(key))continue;
   await p.setViewportSize({width,height:360});
   await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.ok(pre.cast);
   assert.equal(pre.atlas,changed?1:0);
   const limit=process.env.SMOKE?65:305;
   const shots=process.env.SMOKE?(process.env.LOSS?[4,12,17,22,34,44,55]:[]):record&&(process.env.CAPTURE?new RegExp(process.env.CAPTURE).test(key):mode==='dual')?
    (process.env.QUICK?[4,12,17,22,34,44,56,72,114,134,202,212,276,284]:
     [...Array.from({length:35},(_,i)=>i*2),82,94,114,134,190,202,212,240,276,284]):[];
   if(shots.length&&!process.env.SMOKE)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots,limit]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==limit)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
    if(process.env.LOSS&&stop===22){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
    if(process.env.LOSS&&stop===44){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
   }
   assert.equal(tr.at(-1).errors,0);
   const end=tr.at(-1),first=tr.find(r=>r.marks[1][4]>0),on=first?.now??Infinity;
   assert.equal(!!first,mode!=='empty',key);
   if(first){
    assert.ok(tr.some(r=>r.onset.length>0),key+' original impact');
    assert.equal(first.marks[1][0],1.3,key);
    assert.ok(Math.abs(first.marks[1][4]-on-(lv===7?11:8))<1e-7,key);
    assert.equal(first.marks[1][3]>0,lv>=4,key);
   }
   assert.equal(end.marks[2][4],0,key);assert.equal(end.marks[4][4],0,key);
   assert.equal(end.hp[1]===0,mode==='death',key);
   if(mode==='motion')assert.ok(tr.some(r=>r.state[0][0]!==tr[0].state[0][0]),key+' movement');
   const foesOn=tr.find(r=>r.marks[3][4]>0)?.now??Infinity;
   assert.equal(isFinite(foesOn),mode==='dual',key);
   for(const [idx,r] of tr.entries())if(r.render){
    const n=r.marks.filter((m,i)=>{
     const start=i>=3?foesOn:on;
     return r.hp[i]>0&&m[0]===1.3&&m[2]>r.now&&m[4]>r.now&&m[5]==='#ffb347'&&r.now-start>=.43;
    }).length;
    assert.equal(r.crest.length,changed&&!process.env.BROKEN&&!(process.env.LOSS&&idx>22&&idx<=44)?n:0,JSON.stringify({key,now:r.now,n,marks:r.marks,crest:r.crest}));
    for(const [uid,x,y,v] of r.crest)assert.ok(uid>=1&&uid<=6&&x>0&&x<width&&y>0&&y<360&&v>=500&&v<=1700);
    assert.ok(r.layers<=1,key+' single overlay');

   }
   if(mode==='wind')assert.ok(tr.some(r=>r.windMarks>0)&&(!changed||tr.some(r=>r.windMarks>0&&r.crest.length&&r.layers===1)),key+' simultaneous layer');
   rows.push({key,pre,tr});fs.writeFileSync(path.join(out,'partial.json'),JSON.stringify({low,rows}));console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
