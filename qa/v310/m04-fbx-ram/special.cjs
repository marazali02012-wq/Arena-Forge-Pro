'use strict';
// Controlled real-engine baseline, no modifications to the tank.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='tank-evidence',variant]=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310TankQA=(()=>{
 const id='afn_sicrayan_kocbasi';let g=null;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let flight=[],impact=[];
 let pose=[]; const paint=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(...a){
   if(g&&this===ctx&&a.length===9){
    const m=ctx.getTransform();
    if(typeof afM04LandingArt!=='undefined'&&a[0]===afM04LandingArt)
     flight.push([m.e,m.f,a[7],a[8],Math.sign(m.a),a[1]/132+4*a[2]/70]);
    if(a[0]===AF285_FXLIB.fx_302_ram.img)impact.push([a[1],a[2],a[7],a[8],m.e,m.f]);
   }
   if(g&&this===ctx&&arguments[0]?.naturalWidth===640&&arguments[0]?.naturalHeight===480){
     const m=this.getTransform();pose.push([arguments[1]/80+8*arguments[2]/80,m.e,m.f,Math.sign(m.a)]);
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
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;let q=0x310002;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(mode==='other'?'afn_toprak_yarici':id,team,lane,x-dir*.155,1);
    const targets=[.142,.156,.174,.192,.208,.228].map((d,i)=>make('af37_kilicli_asker',foe,lane,actor.x+dir*d,i+2));
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.01,22);
    if(mode==='shield'){targets[0].absorb=9999;targets[0].absorbUntil=25;}
    if(mode==='kill')targets[0].hp=1;
    AFX.clear();units=[actor,...targets,other];g={actor,targets,other,mode,hits:[],errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;return units.map(status);
  },
  step(){
    stop();pose=[];flight=[];impact=[];enemyClock=0;eventClock=0;
    if(g.mode==='cancel'&&g.actor._af285S===1&&!g.cancelled){g.actor.stunUntil=elapsed+12;g.cancelled=true;}
    tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u);
    return {pose:pose.slice(),flight:flight.slice(),impact:impact.slice(),t:elapsed,phase:P?.s||0,p:P?.p||0,hits:g.hits.slice(),
      events:af285Fx.filter(z=>['lib','ability_burst','sheetfx'].includes(z.k)).map(z=>[z.k,z.card,z.t0,z.life,z.x0,z.x1??null,z.lane,z.team,z.a,z.b]),
      portal:[af327Own(af327S).slice(),af327FoePortal(af327S).slice()],actor:status(u),targets:g.targets.map(status),other:status(g.other),
      grave:fallenUnits.map(f=>[f.heroType,f.x,f.graveTile??null]),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  canvas(){return ctx.canvas.toDataURL();},
  steps(n){return Array.from({length:n},()=>this.step());},
  end(){stop();g=null;playing=false;}
 };
})();
`;
async function main(){
 const s=fs.readFileSync(html,'utf8');assert.equal(s.split(marker).length,2);
 const pageHtml=s.replace(marker,probe+marker);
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
  for(const [team,w,lane,mode] of [['ally',740,1,'normal'],['enemy',800,1,'normal'],['ally',740,0,'normal'],['enemy',800,2,'normal'],['ally',740,1,'shield'],['enemy',740,1,'kill'],['ally',740,1,'cancel'],['ally',740,1,'other']]){
   if(process.env.ONE&&results.length)break;
   await page.setViewportSize({width:w,height:360});
   const init=await page.evaluate(args=>window.af310TankQA.setup(...args),[team,lane,mode]);
   const trace=[];
   if(!process.env.QA_NOSHOT&&mode==='normal'&&lane===1){
    for(let i=0;i<41;i++){
     trace.push(await page.evaluate(()=>window.af310TankQA.step()));
     if(i>=0&&i<=39)await page.screenshot({path:path.join(out,team+'-'+i+'.png'),clip:{x:150,y:45,width:w-300,height:150}});
    }
   }
   if(process.env.QA_CANVAS){
     const hash=require('node:crypto').createHash;
     while(trace.length<61){
       const [row,img]=await page.evaluate(()=>{const q=window.af310TankQA,h=q.step();return [h,q.canvas()];});
       row.canvasSHA=hash('sha256').update(img).digest('hex');
       trace.push(row);
     }
   }
   trace.push(...await page.evaluate(n=>window.af310TankQA.steps(n),61-trace.length));
   results.push({team,w,lane,mode,init,trace});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   assert.deepEqual(errors,[]);
   console.log(team,w,lane,mode,trace.flatMap(r=>r.flight).length,trace.flatMap(r=>r.impact).length,trace.at(-1).hits.length);
  }
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
