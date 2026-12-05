'use strict';
// Controlled real-engine baseline, no modifications to the tank.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='tank-evidence',variant]=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310TankQA=(()=>{
 const id='af37_agir_zirhli';let g=null,paint=[],legacy=[];
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const originalPaint=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(...a){
   if(g&&this===ctx&&typeof afFreezeCrystals!=='undefined'&&a[0]===afFreezeCrystals){
     paint.push({x:a[1]+a[3]/2,ground:a[2]+a[4]-2,w:a[3],h:a[4],alpha:ctx.globalAlpha});
   }
   return originalPaint.apply(this,a);
 };
 const originalStroke=CanvasRenderingContext2D.prototype.stroke;
 CanvasRenderingContext2D.prototype.stroke=function(...a){
   if(g&&this===ctx&&ctx.strokeStyle==='#ffffff'&&ctx.lineWidth===1.5&&Math.abs(ctx.globalAlpha-.55)<.0001)legacy.push(1);
   return originalStroke.apply(this,a);
 };
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function status(u){return [u.uid,u.team,u.lane,u.hp,u.x,u.stunUntil||0,u.frozenUntil||0,u.vulnUntil||0,u.vuln||0];}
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
    const actor=make(id,team,lane,x,1);
    const targets=[.032,.075,.12,.16].map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    const ally=make(id,team,lane,x-dir*.09,6);
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.05,7);
    actor._af285R=Infinity; targets[0].hp=11000; targets[0].maxHp=11000;
    units=[actor,...targets,ally,other];g={actor,targets,ally,other,mode,errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;
    return units.map(status);
  },
  cast(team,lv){
    if(af332B){for(const k of ['ally','enemy'])if(af332B[k])Object.assign(af332B[k],{spellMul:1,spellDmg:0,support:0,ccDur:0,spellCd:0});}
    for(const side of [af327E,af327S])if(side?.abil)for(const a of side.abil)if(a)a.cd=999;
    const side=team==='ally'?af327S:af327E,sp=AF332_SPELLS.no_seal;
    if(side.tier)side.tier={...side.tier,abil:1};
    side.abil[0]={sp,lv,cd:0};
    if(!af327Cast(0,g.actor.lane,g.actor.x,side))throw Error('cast rejected: '+af327CastWhy(0,g.actor.lane,side));
    g.ev=side.events.at(-1);
    return {name:g.ev.sp.n,t:g.ev.t1,cool:side.abil[0].cd,ops:g.ev.sp.ops};
  },
  damage(){
    const u=g.targets.find(x=>x.frozenUntil>elapsed);
    if(!u)throw Error('missing a frozen target');
    const hp=u.hp;
    af327DealDamage(u,40,{team:g.actor.team,kind:'spell'});
    return {uid:u.uid,hpLoss:hp-u.hp};
  },
  step(){
    stop();paint=[];legacy=[];enemyClock=0;eventClock=0;tick(last+40);stop();
    const frozen=g.targets.filter(u=>u.hp>0&&u.frozenUntil>elapsed&&u._vis).map(u=>[u._vis.x,u._vis.y,u._vis.px,u._vis.top]);
    return {t:elapsed,units:units.map(status),paint:paint.slice(),legacy:legacy.length,frozen,errors:(window.__arenaForgeTickErrors||0)-g.errors,portals:af327Own(af327S).slice(),foePortals:af327FoePortal(af327S).slice()};
  },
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
  const page=await browser.newPage({viewport:{width:Number(process.env.VIEW_W)||740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310TankQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310TankQA.begin());await page.waitForFunction(()=>window.af310TankQA.ready(),{},{timeout:60000});
  for(const [team,lane,lv] of [['ally',1,1],['enemy',0,4],['ally',2,7],['enemy',1,7]]){
    const mode=team+'-'+lane+'-lv'+lv;
    const init=await page.evaluate(([t,l])=>window.af310TankQA.setup(t,l),[team,lane]);
    const cast=await page.evaluate(([t,l])=>window.af310TankQA.cast(t,l),[team,lv]), trace=[];
    for(let i=0;i<26;i++){
      trace.push(await page.evaluate(()=>window.af310TankQA.step()));
      if([9,12,20].includes(i))await page.screenshot({path:path.join(out,mode+'-'+i+'.png')});
    }
    const damage=await page.evaluate(()=>window.af310TankQA.damage());
    trace.push(...await page.evaluate(()=>window.af310TankQA.steps(96)));
    results.push({mode,init,cast,damage,trace});
  }
  assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results));
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
