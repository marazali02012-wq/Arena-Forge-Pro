'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,n,dashes,onset,geom,cinders,original,wave;
 const paint=ctx.drawImage,dash=ctx.setLineDash,real=draw;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&typeof window.dotQASoulImage!=='undefined'&&a[0]===window.dotQASoulImage){n++;geom.push([a[1],...a.slice(-4),this.globalAlpha]);}
  else if(g&&a[0]===afV310CinderAtlas)cinders++;
  else if(g&&a[0]===afV310WaveAtlas)wave++;
  else if(g&&typeof a[0]?.src==='string'&&a[0].src.startsWith('data:image/webp;base64,UklGRkKbAABXRUJQVlA4WAoAAAAQAAAA/wIAXwAAQUxQSJBa')){onset++;original.push([a[1],...a.slice(-4),this.globalAlpha]);}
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
   (typeof window.dotQASoulImage==='undefined'||window.dotQASoulImage.complete);},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   const make=(t)=>af332MakeSide(t,'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[mode==='other'?'ru_wave':'ru_ash'],{ru_wave:lv,ru_ash:lv});
   const foe=team==='ally'?'enemy':'ally',side=make(team),other=make(foe);
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;
   af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const pos=d=>team==='ally'?d:1-d;
   const t=unit(1,foe,lane,pos(.19)),weak=unit(2,foe,lane,pos(.39)),otherLane=unit(3,foe,(lane+2)%3,pos(.41)),
    far=unit(4,foe,lane,pos(.68)),friend=unit(5,team,lane,pos(.51)),dual=unit(6,team,(lane+1)%3,1-pos(.22));
   t.hp=t.maxHp=1200;
   const tracked=[t,weak,otherLane,far,friend,dual];
   units=tracked.slice(0,mode==='dual'?6:5);
   if(mode==='shield'){t.absorb=140;t.absorbUntil=17;}
   if(mode==='immune')t.immuneUntil=20;
   const errors=window.__arenaForgeTickErrors||0;side.abil[0].cd=other.abil[0].cd=0;
   const cast=af327Cast(0,lane,.83,side);
   g={team,lane,mode,side,other,tracked,errors,idx:0};
   draw(.016);last=performance.now();lastPresentedFrame=last;
   return {cast,W,H,low:LOW_POWER_DEVICE,atlas:typeof window.dotQASoulImage==='undefined'?0:window.dotQASoulImage.naturalWidth};
  },
  step(full=false){
   const i=g.idx++;g.draw=full||i<27||i%16===0||[49,50,128,133,134,135,136,137,160,161,162].includes(i);
   n=dashes=onset=cinders=wave=0;geom=[];original=[];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(g.mode==='dual'&&i===24)af327Cast(0,(g.lane+1)%3,.1,g.other);
   if(g.mode==='lethal'&&i===50)af327DealDamage(g.tracked[0],10000,{team:g.team});
   tick(last+40);stop();
   const marks=g.tracked.map(u=>{const d=u._af334SoulBurn;return d?[d.startHp,d.finalHp,d.started,d.duration,d.until,d.team]:null});
   return {now:elapsed,marks,render:g.draw,stamps:n,cinders,wave,onset,geom,original,hp:g.tracked.map(u=>u.hp),absorb:g.tracked.map(u=>u.absorb||0),
    state:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0]),portal:[allySharedHP,enemySharedHP],
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],
    casts:[af327S.casts,af327E.casts],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,full){return Array.from({length:n},()=>this.step(full));},
  frame(){return ctx.canvas.toDataURL('image/png').split(',')[1];}
 };
})();\n`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');assert.equal(src.split(marker).length,2);
 const marked=src.replace(" const afV310SoulAtlas=new Image();"," const afV310SoulAtlas=new Image();window.dotQASoulImage=afV310SoulAtlas;");
 const page=marked.replace(marker,probe+marker),server=createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(page);});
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
  cases.push(['ally',1,4,800,'dual'],['enemy',0,7,740,'shield'],['ally',2,4,740,'lethal'],['enemy',1,1,800,'immune'],['ally',0,7,740,'other']);
  cases.sort((a,b)=>a[3]-b[3]);
  const rows=[];
  for(const [team,lane,lv,width,mode] of cases){
   const key=[team,lane,lv,width,mode].join('-');
   if(process.env.ONLY&&!key.startsWith(process.env.ONLY))continue;
   if(process.env.SELECT&&!new RegExp(process.env.SELECT).test(key))continue;
   await p.setViewportSize({width,height:360});
   const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);assert.equal(pre.low,low);assert.equal(pre.W,width);assert.ok(pre.cast);
   assert.equal(pre.atlas,changed&&!process.env.BROKEN?960:0);
   const shots=record&&(process.env.CAPTURE?new RegExp(process.env.CAPTURE).test(key):(mode==='dual'||key==='ally-1-4-740-plain'))?(process.env.QUICK?[0,8,10,12,20,22,36,62,110,134,144,166]:Array.from({length:84},(_,i)=>i*2)):[];
   if(shots.length)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots,191]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==191)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
   }
   assert.equal(tr.at(-1).errors,0);
   const first=tr.find(r=>r.marks[0]);const end=tr.at(-1);
   assert.ok(end.marks.every(x=>x===null));
   assert.deepEqual(end.hp.slice(2,3),[700]);assert.equal(end.hp[4],700);assert.equal(end.portal[0],tr[0].portal[0]);assert.equal(end.portal[1],tr[0].portal[1]);
   if(mode==='other'){
     assert.ok(!first);assert.ok(tr.some(r=>r.wave>0));assert.ok(tr.every(r=>r.stamps===0&&r.onset===0));
   }else{
    assert.ok(first&&first.marks[0][3]===5);
    assert.ok(tr.some(r=>r.onset>0));
    const floor=lv===7?.05:.15;
    assert.equal(first.marks[0][1],Math.ceil(1200*floor));
    assert.equal(end.hp[0],mode==='lethal'?0:mode==='immune'?1200:Math.ceil(1200*floor));
    for(const i of [1,3])assert.equal(end.hp[i],lv>=4?Math.ceil(700*floor):700);
    assert.equal(end.hp[5],mode==='dual'?Math.ceil(700*floor):700);
    if(mode==='shield')assert.equal(tr[100].absorb[0],140);
    for(const r of tr)if(r.render){
      const active=r.marks.filter((m,i)=>m&&r.hp[i]>0&&m[4]>r.now);
      const late=active.filter(m=>r.now-m[2]>=.44).length;
      assert.equal(r.stamps,changed&&!process.env.BROKEN?late:0,JSON.stringify({key,r,late}));
      assert.equal(r.onset,active.length-(changed&&!process.env.BROKEN?late:0),key+' original sprite count '+r.now);
      for(const [sx,x,y,w,h,alpha] of r.geom)assert.ok(sx%96===0&&sx>=0&&sx<=864&&w>=36&&w<=56&&Math.abs(h-w*70/96)<1e-8&&alpha>0&&alpha<=.96);
    }
   }
   rows.push({key,pre,tr});fs.writeFileSync(path.join(out,'partial.json'),JSON.stringify({low,rows}));console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
