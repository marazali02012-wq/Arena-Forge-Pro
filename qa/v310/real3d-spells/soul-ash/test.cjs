'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};


 let g,mesh,base,layer,atlas,failCount,oldEffects;
 const pack=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const tex=k=>{let x=pack[k]?.src;return x?.[0]==='@'?pack[x.slice(1)].src:x;};
 const waveTex=tex('afnew_ru_ash'),zoneTex=tex('afnew_ru_wall'),meteorTex=tex('afnew_ru_lava');
 if(typeof afV310SoulDraw==='function'){
  const orig=afV310SoulDraw;
  afV310SoulDraw=function(u0,v,t){
   const yes=orig(u0,v,t);
   if(yes&&g){
    const s=afV310RealSpellSurface,{gl,u}=s,m=afV310SoulMeshes.get(s);
    mesh.push([u0.uid,v.x,v.y,...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center),m.count/3]);
   }
   return yes;
  };
 }
 const image=ctx.drawImage,box=ctx.fillRect,linear=ctx.createLinearGradient,drawGame=draw;
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){
   if(g.fault){failCount++;throw Error('injected composite failure');}
   layer++;
  }else if(g&&a[0]?.src===waveTex)atlas.push([a[1],...a.slice(-4)]);
  else if(g&&a[0]?.src===zoneTex)oldEffects[0]++;
  else if(g&&a[0]?.src===meteorTex)oldEffects[1]++;
  return image.apply(this,a);
 };
 ctx.createLinearGradient=function(...a){
  const grad=linear.apply(this,a);
  if(g&&a[1]===0&&a[3]===0&&Math.abs(a[0]-a[2])>10)g.preGrad=grad;
  return grad;
 };
 ctx.fillRect=function(...a){if(g&&this.fillStyle===g.preGrad&&Math.abs(a[2]-a[3]*1.4)<1e-7)base++;return box.apply(this,a);};
 draw=function(...a){if(!g||g.render)return drawGame(...a);};
 function unit(uid,team,lane,x,hp){
  const type='af37_kilicli_asker',h=heroStats(type);
  return {uid,team,heroType:type,lane,x,hp,maxHp:700,level:1,isRoster:true,speed:0,cd:1e5,attackPeriod:h.period,mass:h.mass,power:h.power,atk:h.atk,phase:0,dots:{},spawnedAt:10,showLabelUntil:0,facingDir:team==='ally'?1:-1,_af285R:Infinity};
 }
 return {
  layoutWidth(){resize(true);return W;},
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}
   finally{window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}stop();},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady;},
  setup(team,lane,lv,mode){
   stop();g=null;playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;enemyClock=0;eventClock=0;
   af330State=0x31064;let seed=0x31064;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
   af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
   allySharedHP=allyTowerMax;enemySharedHP=TOWER_MAX_HP;
   for(let i=0;i<3;i++){allyTowerHP[i]=allyTowerMax;enemyHP[i]=TOWER_MAX_HP;}
   const foe=team==='ally'?'enemy':'ally';
   const make=(t,id)=>af332MakeSide(t,'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});
   const side=make(team,mode==='other'?'ru_wall':'ru_ash'),other=make(foe,mode==='mixed'?'ru_lava':'ru_ash');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d;
   const main=unit(1,foe,lane,at(.58),601),near=unit(2,foe,lane,at(.76),648),rim=unit(3,foe,lane,at(.39),477),
    far=unit(4,foe,lane,at(.20),700),cross=unit(5,foe,(lane+2)%3,at(.48),700),friend=unit(6,team,lane,at(.13),700),
    second=unit(7,team,(lane+1)%3,at(.90),700),secondFar=unit(8,team,(lane+1)%3,at(.54),700);
   main.maxHp=900;rim.maxHp=mode==='replace'?850:900;
   if(mode==='immune')main.immuneUntil=25;
   if(mode==='shield'){main.absorb=500;main.absorbUntil=25;}
   if(mode==='tiny'){main.hp=2;rim.maxHp=700;}
   // Wait gate is checked by the real cast path.
   const tracked=[main,near,rim,far,cross,friend,second,secondFar];
   const extras=Array.from({length:5},(_,i)=>unit(10+i,foe,lane,at(.31+i*.11),700));tracked.push(...extras);
   units=mode==='empty'?[cross,friend]:tracked.slice(0,mode==='cap'?13:mode==='mixed'?8:6);
   if(mode==='barrier'){near.isBarrier=1;near.barrierKind='stone';}
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=3;
   const errors=window.__arenaForgeTickErrors||0,at1=.50;
   if(mode==='mixed'){const ok=af327Cast(0,(lane+1)%3,at(.90),other);if(!ok)throw Error('meteor cast failed');}
   const cast=af327Cast(0,lane,at1,side),event=side.events.filter(x=>x.sp).at(-1);
   g={team,lane,mode,side,other,tracked,errors,i:0,render:true,event,mixedEvent:other.events.find(x=>x.sp)};
   mesh=[];base=layer=failCount=0;atlas=[];oldEffects=[0,0];draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310SoulDraw==='function',m:af327SpellMul(side.type,0,side)*af332Mods(side).dmg,sp:side.abil[0].sp.id};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=28||i%19===0;
   mesh=[];base=layer=failCount=0;atlas=[];oldEffects=[0,0];enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   const u=g.tracked[0];
   if(i===36&&g.mode==='kill')af327DealDamage(u,2000,{team:g.team,kind:'dot',key:'QA'});
   if(i===36&&g.mode==='lowhp')af327DealDamage(u,u.hp-43,{team:g.team,kind:'dot',key:'QA'});
   if(i===36&&g.mode==='heal')af327HealUnit(u,200,null);
   if(i===50&&g.mode==='replace'){g.side.abil[0].cd=0;g.recast=af327Cast(0,g.lane,.5,g.side);g.mixedEvent=g.side.events.filter(x=>x.sp).at(-1);}
   if(i===50&&g.mode==='extend'){g.side.abil[0].lv=1;g.side.abil[0].cd=0;g.recast=af327Cast(0,g.lane,.5,g.side);g.mixedEvent=g.side.events.filter(x=>x.sp).at(-1);}

   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.x,x.sp.r,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x.fizzled||0]:null;
   const dots=g.tracked.map(u=>Object.entries(u.dots).map(([k,v])=>[k,{...v}]));
   const soul=g.tracked.map(u=>u._af334SoulBurn?{...u._af334SoulBurn}:null), eligible=units.filter(u=>u.hp>0&&!u.isBarrier&&u._vis&&u._af334SoulBurn&&elapsed>=u._af334SoulBurn.started+.44&&elapsed<u._af334SoulBurn.until).map(u=>u.uid);
   return {now:elapsed,render:g.render,mesh,base,layer,atlas,oldEffects,failCount,dots,soul,eligible,recast:!!g.recast,casts:[ev(g.event),ev(g.mixedEvent)], hp:g.tracked.map(u=>u.hp),
    absorb:g.tracked.map(u=>u.absorb||0),pos:g.tracked.map(u=>[u.x,u.lane,u.hitFlash||0,u.stunUntil||0,u.slowUntil||0]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],events:[af327S.events.length,af327E.events.length],portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n,all,shot){return Array.from({length:n},(_,i)=>this.step(all||(shot&&i===n-1)));},
  frame(){return ctx.canvas.toDataURL('image/png').split(',')[1];},
  lose(){this.ref=afV310RealSpellSurface;this.ext=this.ref.gl.getExtension('WEBGL_lose_context');if(!this.ext)return false;this.ext.loseContext();return true;},
  gone(){return !!this.ref?.lost();},restore(){this.ext.restoreContext();},restored(){return afV310RealSpellSurface===undefined;},
  copyFail(){g.fault=true;}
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
cases.push(['ally',1,1,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,740,'other'],['enemy',1,7,800,'cap'],
 ['enemy',0,1,740,'empty'],['enemy',2,1,800,'shield'],['ally',0,1,740,'kill'],['ally',0,7,800,'blocked'],['enemy',2,7,740,'blocked'],
 ['ally',1,7,740,'mixed'],['enemy',1,1,800,'immune'],['ally',2,1,740,'tiny'],['ally',2,1,740,'heal'],['enemy',0,1,800,'lowhp'],
 ['ally',1,1,740,'replace'],['enemy',2,7,800,'extend'],['ally',2,4,740,'barrier']);
cases.sort((a,b)=>a[3]-b[3]);const rows=[];
for(const [team,lane,lv,width,mode] of cases){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,!['blocked','empty'].includes(mode));assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?Array.from({length:71},(_,i)=>i*2):[];
 const n=process.env.QUICK?45:['replace','extend'].includes(mode)?205:146,LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
 const indices=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[23,25,30]:[]),...(FAIL?[22,23]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of indices){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===23){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===25){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===22)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),e=last.casts[0],first=tr.find(t=>t.soul.some(Boolean));
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);
 assert.deepEqual(last.portal,tr[0].portal,key+' portal totals');
 if(['blocked','empty','other'].includes(mode))assert.ok(!first,key+' no curse');
 else {
  assert.ok(first,key+' native status');
  assert.ok(first.now>=e[6]-1e-8&&first.now-e[6]<.081,JSON.stringify({key,first:first.now,e}));
  assert.equal(first.soul[0].startHp,mode==='tiny'?2:601);
  assert.equal(first.soul[0].finalHp,mode==='tiny'?1:lv>=7?31:91);
  assert.ok(Math.abs(first.soul[0].until-first.now-5)<1e-7);
  assert.equal(first.soul.slice(0,4).filter(Boolean).length,lv===1?1:4);
  assert.ok(!first.soul[4]&&!first.soul[5]);
  if(mode==='immune')assert.equal(last.hp[0],601);
  if(mode==='shield'&&!process.env.QUICK)assert.deepEqual([last.hp[0],last.absorb[0]],[91,500]);
  if(mode==='kill')assert.equal(last.hp[0],0);
  if(mode==='lowhp')assert.ok(last.hp[0]>0&&last.hp[0]<91);
  if(mode==='tiny'&&!process.env.QUICK)assert.equal(last.hp[0],1);
  if(['plain','preview','heal','extend'].includes(mode)&&!process.env.QUICK)assert.equal(last.hp[0],lv>=7?31:91);
  if(mode==='extend'||mode==='replace'){
   assert.ok(last.recast);
   const second=tr.find(t=>t.casts[1]?.[7]);assert.ok(second);
   if(mode==='extend'){assert.equal(second.soul[0].started,first.now);assert.equal(second.soul[0].finalHp,31);assert.ok(second.soul[0].until>first.soul[0].until);}
   else {assert.equal(second.soul[0].started,second.now);assert.ok(second.soul[0].finalHp<91);}
  }
 }
 for(const [i,t] of tr.entries())if(t.render){
  const expect=changed&&!process.env.NOGL&&!(LOSS&&i>23&&i<=25)&&!(FAIL&&i>23)?Math.min(t.eligible.length,low?3:6):0;
  assert.equal(t.mesh.length,expect,JSON.stringify({key,i,now:t.now,expect,mesh:t.mesh}));
  if(t.mesh.length&&!FAIL)assert.equal(t.layer,1,key);
  for(const [id,x,y,X,Y,N] of t.mesh){assert.ok(t.eligible.includes(id)&&Math.abs(X-x)<.001&&Math.abs(Y-(y+1))<.001&&N===(low?284:512),key+' anchored triangles');}
 }
 if(FAIL){const f=tr[23];assert.ok(f.atlas.length>=1&&f.failCount===1&&f.mesh.length>=1&&f.layer===0,JSON.stringify(f));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hp:last.hp,event:e,mesh:tr.reduce((s,x)=>s+x.mesh.length,0),atlas:tr.reduce((s,x)=>s+x.atlas.length,0),pre2d:tr.reduce((s,x)=>s+x.base,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
