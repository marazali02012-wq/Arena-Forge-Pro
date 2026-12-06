'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let g,crest,onset,flight,wave,layer,aim,mSrc,wSrc;
 if(typeof afV310RealMeteor==='function'){
  const old=afV310RealMeteor;
  afV310RealMeteor=function(f,n,pre){const ok=old(f,n,pre);if(g&&ok){const m=afV310RealMeteorMeshes.get(afV310RealSpellSurface);crest.push([pre?'fall':'impact',f.ev.x,f.ev.lane,m.rock.count,m.tail.count,m.impact.count]);}
   return ok;};
 }
 const paint=ctx.drawImage,real=draw,ring=af327Ring;
 draw=function(...a){if(g&&g.draw===false)return;return real(...a);};
 ctx.drawImage=function(...a){
  if(g&&afV310RealSpellSurface&&a[0]===afV310RealSpellSurface.canvas)layer++;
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
   if(g.mode==='dual'&&i===24)af327Cast(0,(g.lane+1)%3,.5,g.other);
   if(g.mode==='mixed'&&i===50)af327AddDot(g.tracked[6],g.power+17,3,'burn',g.team,'qa-later-stronger');
   if(g.mode==='extend'&&i===40)af327AddDot(g.tracked[0],g.power,5,'burn',g.team,'qa-equal-extension');
   tick(last+40);stop();
   const marks=g.tracked.map(u=>{const d=u.dots.burn;return d?[d.dps,d.until,d.acc,d.tick,d.key??null,d.team]:null});
   const vis=g.tracked.map(u=>u._vis?[u._vis.x,u._vis.y,u._vis.top,u._vis.px]:null);
   return {now:elapsed,marks,render:g.draw,crest,flight,layer,wave,onset,aim,hp:g.tracked.map(u=>u.hp),absorb:g.tracked.map(u=>u.absorb||0),vis,
    state:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0]),portal:[allySharedHP,enemySharedHP],portalDamage:[af327S.portalDmg,af327E.portalDmg],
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
  cases.push(['ally',1,4,800,'dual'],['enemy',0,7,740,'mixed'],['ally',2,4,740,'lethal'],['enemy',1,4,800,'extend'],['ally',0,7,740,'other'],
    ['ally',2,4,740,'edge'],['enemy',2,7,800,'edge'],['ally',1,7,740,'preview'],['enemy',1,7,800,'preview'],['ally',1,4,740,'empty'],['enemy',0,4,800,'immune'],['ally',2,7,800,'shield']);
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
   const limit=process.env.SMOKE?55:119;
   const shots=process.env.LOSS?[4,8,12,17,22,28]:record&&mode==='preview'&&(!process.env.CAPTURE||new RegExp(process.env.CAPTURE).test(key))?
     (process.env.QUICK?[2,5,8,11,14,17,20,24,27,32,40,72,94]:[...Array.from({length:35},(_,i)=>i),40,56,72,88,94]):[];
   if(shots.length)await p.evaluate(()=>dotQA.__dense=true);else await p.evaluate(()=>dotQA.__dense=false);
   let tr=[],idx=0;
   for(const stop of [...shots.filter(i=>i<limit),limit]){
    tr.push(...await p.evaluate(n=>dotQA.steps(n,!!dotQA.__dense),stop+1-idx));idx=stop+1;
    if(stop!==limit)fs.writeFileSync(path.join(out,key+'-'+stop+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
    if(process.env.LOSS&&stop===4){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
    if(process.env.LOSS&&stop===12){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
   }
   assert.equal(tr.at(-1).errors,0);
   const end=tr.at(-1),from=tr.find(r=>r.hp[0]<700);
   assert.equal(!!from,mode!=='empty',key);
   assert.equal(end.hp[2],700,key+' other lane');
   assert.equal(end.hp[4],700,key+' friend');
   assert.equal(end.hp[5],700,key+' far');
   assert.equal(end.hp[6]===0,mode==='lethal',key+' death case');
   assert.equal(end.hp[7]<700,mode==='dual',key+' dual');
   assert.equal(end.portalDamage.some(v=>v>0),mode==='edge',key+' portal');
   if(mode==='other'){
    assert.ok(tr.some(r=>r.wave>0)&&tr.every(r=>r.crest.length===0&&r.onset.length===0),key);
   }else{
    assert.ok(tr.some(r=>r.onset.length>0),key);
    const radiusHit=end.hp[3]<700;assert.equal(radiusHit,lv===7&&mode!=='empty',key+' level radius');
    const base=tr.find(r=>r.now+1e-8>=10.6);
    const second=tr.find(r=>r.hp[7]<700)?.now??Infinity;
    assert.equal(base.hp[0]<700,mode!=='empty',key);
    assert.equal(base.marks[0]!=null,lv!==1&&mode!=='empty',key);
    if(lv===1)assert.ok(tr.every(r=>r.marks.every(m=>m===null)),key);
    if(lv>1&&mode==='plain')assert.ok(end.hp[0]<base.hp[0],key+' dot');
    if(mode==='immune')assert.equal(base.hp[6],700,key);
    if(mode==='shield')assert.equal(base.hp[6],700,key);
    const first0=10.6,second0=11.56;
    for(const [i,r] of tr.entries())if(r.render){
     const calcs=[first0,...(mode==='dual'?[second0]:[])].filter((t,j)=>r.now>=10+(j?.96:0)&&r.now-t<=.28);
     const n=calcs.length;
     const enabled=changed&&!process.env.BROKEN&&!(process.env.LOSS&&i>4&&i<=12);
     for(const [kind,x,l,rock,tail,impact] of r.crest)assert.ok(['fall','impact'].includes(kind)&&x>=.03&&x<=.97&&l>=0&&l<=2&&rock>250&&tail>400&&impact>80);
     assert.ok(r.layer<=1,key+' single shared composite');
     if(mode!=='dual'&&Math.abs(r.now-first0-.28)>1e-7)assert.equal(r.crest.length,enabled?n:0,JSON.stringify({key,i,n,crest:r.crest,now:r.now}));
    }

   }
   rows.push({key,pre,tr});fs.writeFileSync(path.join(out,'partial.json'),JSON.stringify({low,rows}));console.log(key,JSON.stringify(tr.at(-1).hp));
  }
  assert.ok(rows.length);assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
