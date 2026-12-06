'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2),low=process.env.LOW==='1',changed=process.env.NEW==='1',record=process.env.MOVIE==='1';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.dotQA=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};


 let g,mesh,layer,atlas,failCount;
 const pack=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
 const pic=pack.afnew_te_circle?.src,tex=pic?.[0]==='@'?pack[pic.slice(1)]?.src:pic;
 if(typeof afV310VerdantDraw==='function'){
  const draw0=afV310VerdantDraw;
  afV310VerdantDraw=function(u0,v,t){
   const yes=draw0(u0,v,t);
   if(yes&&g){
    const s=afV310RealSpellSurface,{gl,u}=s,m=afV310VerdantMeshes.get(s);
    mesh.push([u0.uid,v.x,v.y,...gl.getUniform(gl.getParameter(gl.CURRENT_PROGRAM),u.Center),m.count/3]);
   }
   return yes;
  };
 }
 const image=ctx.drawImage,drawGame=draw,heal=af327HealUnit,resolve=af327Resolve;
 let current=null;
 af327Resolve=function(ev){current=ev;try{return resolve(ev);}finally{current=null;}};
 af327HealUnit=function(u,a,by,quiet){
  const before=u.hp,h=heal(u,a,by,quiet);
  if(g&&current?.sp?.id==='te_circle')g.receipts.push([u.uid,elapsed,a,before,u.hp,h,current.side.team]);
  return h;
 };
 ctx.drawImage=function(...a){
  if(g&&a[0]===afV310RealSpellSurface?.canvas){
   if(g.fault){failCount++;throw Error('injected composite failure');}
   layer++;
  }else if(g&&tex&&a[0]?.src===tex)atlas++;
  return image.apply(this,a);
 };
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
   const make=(t,id,level,hero)=>af332MakeSide(t,hero,12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:level});
   const side=make(team,'te_circle',lv,'terrin'),other=make(foe,mode==='mixed'?'va_cyclone':'te_circle',7,mode==='mixed'?'valen':'terrin');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const main=unit(1,team,lane,at(.36),330),near=unit(2,team,lane,at(.54),695),full=unit(3,team,lane,at(.70),700),
     outside=unit(4,team,cross,at(.45),390),enemy=unit(5,foe,lane,at(.62),301),dead=unit(6,team,lane,at(.82),0);
   const tracked=[main,near,full,outside,enemy,dead];
   if(mode==='cap')tracked.push(...Array.from({length:6},(_,i)=>unit(10+i,team,lane,at(.11+.12*i),404)));
   if(mode==='full'){main.hp=near.hp=700;}
   if(mode==='poison')main.dots.poison={key:AF264.poison,until:20,dps:0,acc:0,tick:0,team:foe};
   if(mode==='haste'){main.hasteUntil=28;near.hasteUntil=12;}
   if(mode==='barrier')near.isBarrier=1;
   if(mode==='buried')main._afp179Buried=1;
   if(mode==='empty')units=[outside,enemy];else units=tracked.slice();
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0;
   const cast=af327Cast(0,lane,.5,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,errors,i:0,render:true,event,mixedEvent:other.events.find(x=>x.sp),receipts:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310VerdantDraw==='function',sp:side.abil[0].sp.id,
    amount:700*(lv>=7?.30:.22)*af327SpellMul(side.type,0,side)*af332Mods(side).sup};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<=29||i%11===0;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   const u=g.tracked[0];
   if(i===16&&g.mode==='kill')af327DealDamage(u,2000,{team:g.foe,key:'QA'});
   if(i===15&&g.mode==='move')u.x+=g.team==='ally'?.045:-.045;
   if(i===28&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.5,g.side);g.mixedEvent=g.side.events.filter(x=>x.sp).at(-1);}
   if(i===23&&g.mode==='other-heal')af327HealUnit(g.tracked[3],101,null);
   if(i===24&&g.mode==='preview'){
     const f=g.tracked[0]; f.x+=g.team==='ally'?.027:-.027;
   }
   tick(last+40);stop();
   const ev=x=>x?[x.sp.id,x.side.team,x.lane,x.t0,x.t1,x.done,x.dealt,x.hits,x._afxUnits?.map(u=>u.uid)??[]]:null;
   const eligible=units.filter(u=>u.hp>0&&u._vis&&g.receipts.some(r=>r[0]===u.uid&&r[5]>0&&elapsed-r[1]>=.13&&elapsed-r[1]<1.00)
     &&(()=>{const last=g.receipts.filter(r=>r[0]===u.uid&&r[5]>0).at(-1);const t=elapsed-last[1];return t>=.13&&t<1.00;})()).map(u=>u.uid);
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,eligible,casts:[ev(g.event),ev(g.mixedEvent)],receipts:g.receipts.map(x=>[...x]),heal:[af327S.heal,af327E.heal],
    hp:g.tracked.map(u=>u.hp),status:g.tracked.map(u=>[u.x,u.lane,u.hasteUntil||0,u._afHealAt||0,!!u.dots?.poison]),
    cd:[af327S.abil[0].cd,af327E.abil[0].cd],portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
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


const scenarios=Array.from({length:18},(_,i)=>[i<9?'ally':'enemy',i%3,[1,4,7][Math.floor(i%9/3)],i%2?800:740,'plain']);
scenarios.push(['ally',1,4,740,'preview'],['enemy',2,7,800,'preview'],['ally',0,7,800,'mixed'],['enemy',1,7,740,'dual'],
 ['ally',1,4,800,'full'],['enemy',1,7,740,'empty'],['ally',0,7,740,'cap'],['ally',2,1,800,'poison'],
 ['enemy',2,4,800,'haste'],['enemy',1,4,800,'blocked'],['ally',1,4,740,'buried'],
 ['enemy',2,7,740,'refresh'],['ally',2,1,800,'kill'],['ally',1,1,740,'move'],['enemy',2,7,800,'other-heal'],['ally',0,4,740,'barrier']);
const rows=[];
for(const [team,lane,lv,width,mode] of scenarios.sort((a,b)=>a[3]-b[3])){
 const key=[team,lane,lv,width,mode].join('-');
 if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
 await p.setViewportSize({width,height:360});await p.waitForFunction(w=>innerWidth===w&&dotQA.layoutWidth()===w,width);
 const pre=await p.evaluate(a=>dotQA.setup(...a),[team,lane,lv,mode]);
 assert.equal(pre.low,low);assert.equal(pre.W,width);assert.equal(pre.cast,mode!=='blocked');assert.equal(pre.real,changed);
 const shots=record&&mode==='preview'?Array.from({length:32},(_,i)=>i):[];
 const n=process.env.QUICK?42:['haste','refresh','full'].includes(mode)?155:52;
 const LOSS=process.env.LOSS==='1',FAIL=process.env.FAIL==='1';
 const ind=[...new Set([n-1,...shots.filter(i=>i<n),...(LOSS?[16,18,22]:[]),...(FAIL?[15,16]:[])])].sort((a,b)=>a-b);
 let tr=[],idx=0;
 for(const i of ind){
  tr.push(...await p.evaluate(([n,d,s])=>dotQA.steps(n,d,s),[i+1-idx,LOSS||FAIL||process.env.DENSE==='1',shots.includes(i)]));idx=i+1;
  if(shots.includes(i))fs.writeFileSync(path.join(out,key+'-'+String(i).padStart(3,'0')+'.png'),Buffer.from(await p.evaluate(()=>dotQA.frame()),'base64'));
  if(LOSS&&i===16){assert.ok(await p.evaluate(()=>dotQA.lose()));await p.waitForFunction(()=>dotQA.gone());}
  if(LOSS&&i===18){await p.evaluate(()=>dotQA.restore());await p.waitForFunction(()=>dotQA.restored());}
  if(FAIL&&i===15)await p.evaluate(()=>dotQA.copyFail());
 }
 const last=tr.at(-1),k=team==='ally'?0:1,first=tr.find(r=>r.casts[0]?.[5]);
 assert.ok(tr.every(r=>!r.errors&&r.layer<=1),key);
 assert.deepEqual(last.portal,tr[0].portal,key);
 if(pre.cast){
   assert.ok(first,key);
   const t=first.receipts.filter(r=>r[6]===team);
   const targets=mode==='empty'?[]:[1,2,3,...(mode==='cap'?[10,11,12,13,14,15]:[])];
   assert.deepEqual(t.map(x=>x[0]).sort((a,b)=>a-b),targets,key);
   for(const [id,at,a,b,p,h] of t){
    assert.ok(Math.abs(a-pre.amount)<1e-7&&Math.abs(h-(id===1&&mode==='buried'?0:Math.min(700-b,a)))<1e-7&&h===p-b,key+JSON.stringify(t));
   }
   if(mode!=='empty'){
    assert.equal(first.status[0][2],mode==='haste'?28:lv>=4?first.now+5:0,key);
    assert.equal(first.status[2][2],lv>=4?first.now+5:0,key+' full has genuine haste at level 4+');
   }
   if(mode==='poison')assert.equal(first.status[0][4],false,key+' native cleanse');
   if(mode==='other-heal')assert.equal(last.hp[3],491,key);
   if(mode==='kill')assert.equal(last.hp[0],0,key);
   if(mode==='refresh')assert.ok(last.receipts.filter(r=>r[0]===1).length>=2,key);
   assert.notEqual(first.hp[5],700,key+' no resurrection');
 }else assert.ok(!first,key);
 for(const [i,r] of tr.entries())if(r.render){
  const bad=!!process.env.NOGL||LOSS&&i>16&&i<=18||FAIL&&i>15;
  const want=changed&&(!bad||FAIL&&i===16)?Math.min(r.eligible.length,low?3:6):0;
  assert.equal(r.mesh.length,want,JSON.stringify({key,i,want,mesh:r.mesh,eligible:r.eligible}));
  for(const [id,x,y,X,Y,n] of r.mesh){
   assert.ok(r.eligible.includes(id)&&Math.abs(x-X)<.001&&Math.abs(Y-y-1)<.001&&n===(low?260:664),key+JSON.stringify({id,x,y,X,Y,n}));
  }
  if(r.mesh.length&&!bad)assert.equal(r.layer,1,key);
 }
 if(FAIL){const r=tr[16];assert.ok(r.failCount===1&&r.mesh.length&&r.layer===0,JSON.stringify(r));}
 rows.push({key,pre,trace:tr});fs.writeFileSync(path.join(out,'result.json'),JSON.stringify({low,rows}));
 console.log(key,JSON.stringify({hp:last.hp,heal:last.heal,receipts:last.receipts.length,mesh:tr.reduce((s,x)=>s+x.mesh.length,0),atlas:tr.reduce((s,x)=>s+x.atlas,0)}));
}
assert.ok(rows.length);assert.deepEqual(errors,[]);
 } finally{if(b)await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
