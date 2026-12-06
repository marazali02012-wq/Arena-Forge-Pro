'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g, crest, generic, onset, onsetSrc;
 const paint=ctx.drawImage,real=draw;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&typeof afV310VowAtlas!=='undefined'&&a[0]===afV310VowAtlas)crest.push(a.slice(1));
  else if(g&&a[0]===afStatusCueImages.buff)generic.push(a.slice(1));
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
   const make=t=>af332MakeSide(t,'ruul',12,t==='enemy'?{abil:2,lv:12}:null,['ru_spirit'],{ru_spirit:lv});
   const foe=team==='ally'?'enemy':'ally',side=make(team),other=make(foe),dir=team==='ally'?1:-1;
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const u=unit(1,team,lane,.47-dir*.08),v=unit(2,team,lane,.47-dir*.02), cross=unit(3,team,(lane+1)%3,.47),
     target=unit(4,foe,lane,.47+dir*.12),far=unit(5,foe,(lane+2)%3,.56),otherSide=unit(6,foe,lane,.62);
   const tracked=[u,v,cross,target,far,otherSide];units=(mode==='empty'?[cross,target,far,otherSide]:tracked).slice();
   if(mode==='motion'){u.speed=.025;u.cd=1.1;}
   if(mode==='strong'){u.buffUntil=24;u.buffDamage=1.8;u.buffPeriod=.75;u._af327BuffUntil=24;u._af327BuffColor='#7af';}
   if(mode==='death')v.hp=12;
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,.50,side);
   g={team,lane,lv,mode,side,other,tracked,errors,idx:0};
   crest=[];generic=[];onset=[];draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof afV310VowAtlas==='undefined'?0:afV310VowAtlas.naturalWidth};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||i<27||i%17===0||[202,203,204,205,277,278,279,280].includes(i);
   crest=[];generic=[];onset=[];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(g.mode==='dual'&&i===35)af327Cast(0,g.lane,.5,g.other);
   if(g.mode==='death'&&i===37)af327DealDamage(g.tracked[1],90,{team:g.other.team});
   if(g.mode==='overwrite'&&i===35){
    const side={...g.side,team:g.team},sp={id:'qa-other',c:'#91cfff',aim:'lane',ops:[{k:'buff',dmg:1.5,dur:3}]};
    af327Resolve({side,sp,mul:1,lane:g.lane,x:.5,hits:0,dealt:0,t1:elapsed});
   }
   tick(last+40);stop();
   return {now:elapsed,render:g.draw,crest,generic,onset,hp:g.tracked.map(u=>u.hp),marks:g.tracked.map(u=>[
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
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
  const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
  p.setDefaultTimeout(120000);
  await p.addInitScript(l=>{localStorage.setItem('afpFtueOffV1','1');Object.defineProperty(navigator,'hardwareConcurrency',{value:8});Object.defineProperty(navigator,'deviceMemory',{value:8});if(l)localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:true}));},low);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.dotQA);
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>dotQA.start());await p.waitForFunction(()=>dotQA.ready());
  const cases=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
  cases.push(['ally',1,4,740,'dual'],['enemy',0,7,740,'strong'],['ally',2,4,800,'death'],
   ['enemy',1,4,800,'overwrite'],['ally',0,7,740,'empty'],['ally',1,4,800,'motion']);
  cases.sort((a,b)=>a[3]-b[3]);
  const rows=[];
  for(const [team,lane,lv,width,mode] of cases){
   const key=[team,lane,lv,width,mode].join('-');
   if(process.env.ONLY&&!key.startsWith(process.env.ONLY))continue;
   if(process.env.SELECT&&!new RegExp(process.env.SELECT).test(key))continue;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.ok(pre.cast);
   assert.equal(pre.atlas,changed&&!process.env.BROKEN?768:0);
   const shots=record&&(process.env.CAPTURE?new RegExp(process.env.CAPTURE).test(key):(mode==='dual'||mode==='motion'))?(process.env.QUICK?[4,12,16,22,26,34,54,72,90,114,134]:[...Array.from({length:62},(_,i)=>i*2),195,204,205,206,212,276,281,294]):[];
   if(shots.length)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots,305]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==305)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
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
   for(const r of tr)if(r.render){
    const n=r.marks.filter((m,i)=>{
     const start=i>=3?foesOn:on;
     return r.hp[i]>0&&m[0]===1.3&&m[2]>r.now&&m[4]>r.now&&m[5]==='#ffb347'&&r.now-start>=.60;
    }).length;
    assert.equal(r.crest.length,changed&&!process.env.BROKEN?n:0,JSON.stringify({key,now:r.now,n,marks:r.marks,crest:r.crest}));
    for(const [sx,sy,sw,sh,x,y,w,h] of r.crest)assert.ok(sx%96===0&&sx>=0&&sx<=672&&sy===0&&sw===96&&sh===80&&w>=21&&w<=38&&Math.abs(w*80/96-h)<1e-7&&x>0&&x<width&&y>0&&y<360);
   }
   rows.push({key,pre,tr});fs.writeFileSync(path.join(out,'partial.json'),JSON.stringify({low,rows}));console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
