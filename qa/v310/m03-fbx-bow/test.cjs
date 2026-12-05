'use strict';
// Controlled real-engine baseline, no modifications to the tank.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='tank-evidence',variant]=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310TankQA=(()=>{
 const id='af37_orman_okcu';let g=null;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let flight=[],impact=[],ash=[],stock=[],normal=[];
 window.__m03Stock=shot=>{if(g&&shot.u===g.actor)stock.push(shot.kind);};
 const autoHit=af323ApplyHit;
 af323ApplyHit=function(u,v,...args){const hp=v.hp,res=autoHit.call(this,u,v,...args);
   if(g&&u===g.actor)normal.push([elapsed,v.uid,hp,v.hp]);return res;};
 const paint=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(...a){
   if(g&&this===ctx){
    const tr=this.getTransform();
    if(typeof afM03AshArrow!=='undefined'&&a[0]===afM03AshArrow)
     ash.push([tr.e,tr.f,a[3],a[4],Math.sign(tr.a)]);
    if(typeof afM03FrostFlight!=='undefined'&&a[0]===afM03FrostFlight)
     flight.push([tr.e,tr.f,a[3],this.globalAlpha,Math.sign(tr.a)]);
    if(a.length===9&&a[0]===afp298Img(20))impact.push([a[1],a[2],a[7],a[8],tr.e,tr.f]);
   }
   return paint.apply(this,a);
 };
 const dmg=af285Dmg;
 af285Dmg=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount});return ret;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function status(u){return [u.uid,u.x,u.hp,u.slowUntil||0,u.slow||0,u._af285ArrowSlow??null];}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,mode='normal'){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;profile.battles=0;profile.worldLevel=team==='enemy'?4:1;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;let q=0x310002;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(mode==='other'?'af37_kesifci':id,team,lane,x-dir*.14,1);
    const target=make('af37_agir_zirhli',foe,lane,x+dir*(mode.startsWith('skill')?.085:-.029),2);
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.07,7);
    if(!mode.startsWith('skill')&&mode!=='cancel'){actor.cd=.90;actor._af285R=Infinity;}
    normal=[];
    if(mode==='shield'||mode==='skillshield'){target.absorb=99999;target.absorbUntil=25;}
    if(mode==='kill'||mode==='skillkill')target.hp=1;
    AFX.clear();units=[actor,target,other];g={actor,target,other,mode,hits:[],errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;return units.map(status);
  },
  step(){
    stop();flight=[];impact=[];ash=[];stock=[];enemyClock=0;eventClock=0;
    if(g.mode==='cancel'&&g.actor._af285S===1&&!g.cancelled){g.actor.stunUntil=elapsed+12;g.cancelled=true;}
    tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),S=u._af321;
    const wrists=S?.V&&S?.K?[0,1].map(i=>{const h=S.K.rig[i?'hR':'hL'];return AF321.bonePoint(S.K,S.M,AF321.BONES.FA[i],h[0],h[1],S.V);}):null;
    const muzzle=S?.V&&S?.K?AF321.muzzlePoint(S.K,S.M,S.V):null;
    return {bow:S?.P?.m03Grip??null,muzzle,wrists,hitCount:u._afHits??0,ash:ash.slice(),stock:stock.slice(),normal:normal.slice(),flight:flight.slice(),impact:impact.slice(),t:elapsed,phase:P?.s||0,p:P?.p||0,hits:g.hits.slice(),
      events:af285Fx.filter(z=>['scout_arrow','ability_burst','sheetfx'].includes(z.k)).map(z=>[z.k,z.card,z.t0,z.life,z.x0,z.x1??null,z.lane,z.team,z.a,z.b]),
      portal:[af327Own(af327S).slice(),af327FoePortal(af327S).slice()],actor:status(u),target:status(g.target),other:status(g.other),
      shots:af323Shots.filter(s=>s.u===g.actor).map(s=>[s.kind,s.t0,s.t1,s.paintFromX,s.paintTargetX,s.target?.uid??null,s.x0??null,s.y0??null]),
      resolved:af323Resolved.filter(s=>s.u===g.actor).map(s=>[s.kind,s.t0,s.t1,s.resolvedAt,s.target?.uid??null,!!s.fizzled]),
      graves:fallenUnits.map(f=>[f.heroType,f.x,f.graveTile??null]),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  steps(n){return Array.from({length:n},()=>this.step());},
  end(){stop();g=null;playing=false;}
 };
})();
`;
async function main(){
 const s=fs.readFileSync(html,'utf8');assert.equal(s.split(marker).length,2);
 const pageHtml=s.replace(marker,probe+marker).replace("  }else if(p.kind==='arrow'){\n    const L=","  }else if(p.kind==='arrow'){\n    window.__m03Stock?.(p);\n    const L=");
 const server=createServer((req,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(pageHtml);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const results=[];
 try{
  browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310TankQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310TankQA.begin());await page.waitForFunction(()=>window.af310TankQA.ready(),{},{timeout:60000});
  const cases=[['ally',740,1,'normal'],['enemy',800,1,'normal'],['ally',740,0,'normal'],['enemy',800,2,'normal'],
   ['ally',740,1,'skill'],['enemy',800,1,'skill'],['ally',800,2,'skill'],['enemy',740,0,'skill'],['ally',740,1,'shield'],
   ['enemy',740,1,'kill'],['ally',740,1,'skillshield'],['enemy',740,1,'skillkill'],['ally',740,1,'cancel'],['ally',740,1,'other']];
  for(const [team,w,lane,mode] of cases){
   if(process.env.ONE&&results.length)break;
   await page.setViewportSize({width:w,height:360});
   const init=await page.evaluate(args=>window.af310TankQA.setup(...args),[team,lane,mode]);
   const trace=[],capture=process.env.CAPTURE!=='0'&&lane===1&&['normal','skill'].includes(mode),dir=path.join(out,'motion',mode,team);
   if(capture)fs.mkdirSync(dir,{recursive:true});
   if(capture){for(let i=0;i<36;i++){
      const r=await page.evaluate(()=>window.af310TankQA.step());trace.push(r);
      if(mode==='skill'?i>=1&&i<=23:i>=13&&i<=35)
       await page.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.png'),clip:{x:201,y:54,width:w-402,height:147}});
   }}
   trace.push(...await page.evaluate(n=>window.af310TankQA.steps(n),100-trace.length));
   results.push({team,w,lane,mode,init,trace});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results));
   assert.deepEqual(errors,[]);
   console.log(team,w,lane,mode,trace.flatMap(r=>r.ash).length,trace.flatMap(r=>r.flight).length,trace.filter(r=>r.bow).length);
  }
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
