'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afRamEntryQA=(()=>{
 let g=null,painted=[],arts=null;
 const original=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(...a){
  if(g&&this===ctx&&a.length===9){
    const im=a[0],w=im.naturalWidth,h=im.naturalHeight;
    const key=w===656&&h===82?'iron':w===576&&h===72?'swordEntry':w===576&&h===576?'grave':arts?.get(im.src);
    if(key){const m=ctx.getTransform();painted.push({key,frame:a[1]/a[3],w:a[7],h:a[8],dir:Math.sign(m.a),x:m.e,y:m.f});}
  }
  return original.apply(this,a);
 };
 function source(){
   const a=JSON.parse(document.getElementById('afxAssets').textContent).sheets;
   return new Map(['summon_circle','summon_circle_red'].map(k=>[a[k].src.startsWith('@')?a[a[k].src.slice(1)].src:a[k].src,k]));
 }
 function stop(){if(af316Raf)cancelAnimationFrame(af316Raf);}
 function state(u){return [u.team,u.heroType,u.lane,u.x,u.hp,u.maxHp,u.spawnedAt,u.facingDir||0];}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,kind){
   stop();playing=true;battlePaused=false;gameMode='duel';gameSpeed=1;elapsed=10;
   window.__AFPOnlineContext=null;window.__afSeed=0x310056;af330State=0x310056;
   let q=0x310056;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
   enemyClock=0;eventClock=0;af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
   AFX.clear();arts||=source();
   const type=kind==='other'?'af37_kilicli_asker':'afn_toprak_yarici',x=team==='ally'?.34:.66;
   af329Start();
   af329Decide=()=>null;
   if(team==='ally'){
    if(!spawnSelectedHero(type,lane,x))throw Error('ally never placed');
   }else{
    enemyEnergy=10;af329.hand=[{id:'qaCard',type}];af329.cd[type]=0;
    const o=af329Command({type:'playCard',cardId:'qaCard',lane,x,peerLevel:1});
    if(!o.ok)throw Error('enemy never placed '+JSON.stringify(o));
   }
   const u=units.find(v=>v.team===team&&v.heroType===type);
   if(!u)throw Error('no deployed unit');
   if(kind==='late')u.spawnedAt=elapsed-1.2;
   g={u,kind,errors:window.__arenaForgeTickErrors||0,team,lastHit:null};
   last=performance.now();lastPresentedFrame=last;
   return {unit:state(u),count:units.length,enemyEnergy,portals:[af327Own(af327S).slice(),af327FoePortal(af327S).slice()]};
  },
  step(){
   stop();painted=[];enemyClock=0;eventClock=0;tick(last+40);stop();
   return {t:elapsed,visuals:painted.slice(),units:units.map(state),fallen:fallenUnits.map(f=>[f.heroType,f.graveTile,f.life,f.x]),
     alive:units.includes(g.u),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  kill(){
    g.lastHit=af327DealDamage(g.u,1e5,{team:g.team==='ally'?'enemy':'ally',kind:'spell',text:false});
    if(g.u.hp>0)throw Error('controlled damage did not reach zero');
  }
 };
})();
`;
async function main(){
 const s=fs.readFileSync(source,'utf8');assert.equal(s.split(marker).length,2);
 const h=s.replace(marker,probe+marker),server=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(h);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:740,height:360}}),errors=[];
  pg.on('pageerror',e=>errors.push(String(e)));
  await pg.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await pg.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await pg.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await pg.waitForFunction(()=>window.afp309BootReady===true&&window.afRamEntryQA,{},{timeout:90000});
  const guest=pg.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await pg.evaluate(()=>window.afRamEntryQA.begin());await pg.waitForFunction(()=>window.afRamEntryQA.ready(),{},{timeout:60000});
  const cases=[[740,'ally',1,'fresh'],[800,'enemy',1,'fresh'],[740,'ally',0,'fresh'],[800,'enemy',2,'fresh'],[740,'ally',1,'other'],[740,'enemy',1,'late']];
  const results=[];
  for(const [w,team,lane,kind] of cases){
   if(process.env.ONE&&results.length)break;
   await pg.setViewportSize({width:w,height:360});
   await pg.waitForTimeout(160);
   await pg.evaluate(()=>window.afRamEntryQA.ready());
   const init=await pg.evaluate(a=>window.afRamEntryQA.setup(...a),[team,lane,kind]);
   const trace=[];
   for(let i=0;i<30;i++){
    if(i===17)await pg.evaluate(()=>window.afRamEntryQA.kill());
    trace.push(await pg.evaluate(()=>window.afRamEntryQA.step()));
    if(false){
     const x=Math.round(w*(team==='ally'?.32:.67))-130;
     await pg.screenshot({path:path.join(out,team+'-'+i+'.png'),clip:{x,y:55,width:260,height:140}});
    }
   }
   results.push({w,team,lane,kind,init,trace});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   assert.deepEqual(errors,[]);
   console.log(w,team,lane,kind,trace.flatMap(x=>x.visuals).filter(x=>x.key==='summon_circle'||x.key==='summon_circle_red').length);
  }
 }finally{await b?.close();server.close();}
}
main().catch(x=>{console.error(x);process.exitCode=1;});
