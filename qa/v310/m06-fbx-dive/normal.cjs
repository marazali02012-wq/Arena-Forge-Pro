'use strict';
// Controlled real-engine baseline, no modifications to the tank.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='tank-evidence',variant]=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310TankQA=(()=>{
 const id='afn_bulut_dalgici';let g=null;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let frameRings=[],frameWards=[],impacts=[],oldImpacts=[],solid=[],basic=[],shared=[];let punchSrc=null,actorHits=[];
 let pose=[]; const paint=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(...args){
   if(g&&this===ctx&&typeof afM02WardSprite!=='undefined'&&args[0]===afM02WardSprite){
     const m=this.getTransform();frameWards.push({x:m.e,y:m.f,side:Math.sign(m.a),w:args[3],h:args[4]});
   }
   if(g&&this===ctx){
     if(args.length===9&&args[0].naturalWidth===544&&args[0].naturalHeight===68&&args[3]===68)
       basic.push({px:args[7],frame:args[1]/68+args[2]/68,dir:Math.sign(ctx.getTransform().a)});
     if(args.length===9&&punchSrc&&args[0].src===punchSrc)shared.push(args[1]/args[3]);
     const m=this.getTransform();
     if(typeof afM02GroundSolid!=='undefined'&&args[0]===afM02GroundSolid)
       solid.push({w:args[7],h:args[8],dir:Math.sign(m.a),frame:args[1]/112+4*args[2]/44,originX:m.e,originY:m.f});
     if(typeof afM02ImpactPlate!=='undefined'&&args[0]===afM02ImpactPlate)
       impacts.push({w:args[3],h:args[4],dir:Math.sign(m.a),alpha:this.globalAlpha});
     if(args.length===9&&args[0]===afp298Img(1))
       oldImpacts.push({w:args[7],h:args[8]});
   }
   if(g&&this===ctx&&arguments[0]?.naturalWidth===1088&&arguments[0]?.naturalHeight===816&&arguments[3]===136){const m=this.getTransform();pose.push([arguments[1]/136+8*arguments[2]/136,m.e,m.f,Math.sign(m.a)]);}
   return paint.apply(this,args);
 };
 const ring=af327Ring;
 af327Ring=function(x,y,rx,ry,color,...args){
   if(g)frameRings.push({x,y,rx,ry,color});
   return ring.call(this,x,y,rx,ry,color,...args);
 };
 const atk=af323ApplyHit;
 af323ApplyHit=function(u,v,...args){const before=v.hp,r=atk.call(this,u,v,...args);
   if(g&&u===g.actor)actorHits.push({t:elapsed,uid:v.uid,before,after:v.hp});return r;};
 const dmg=af285Dmg;
 af285Dmg=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount});return ret;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed-4,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function uAuditRender(){frameRings=[]; draw(.016);}
 function status(u){return {uid:u.uid,x:u.x,hp:u.hp,dr:u.dr||0,drUntil:u.drUntil||0,absorb:u.absorb||0,absorbUntil:u.absorbUntil||0};}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,mode='normal',clean=false){
    stop();playing=true;battlePaused=false;gameMode=mode==='portal'?'arena':'duel';gameSpeed=1;elapsed=10;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;let q=0x310002;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
    AFX.clear();actorHits=[];
    if(!punchSrc){const a=JSON.parse(document.getElementById('afxAssets').textContent).sheets;let x=a.dagger_stab.src;
      punchSrc=x.startsWith('@')?a[x.slice(1)].src:x;}
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=mode==='portal'?(team==='ally'?.86:.14):.5;
    const actor=make(mode==='other'?'afn_alize_bicakli':mode==='tank'?'af37_agir_zirhli':id,team,lane,x,1);
    if(!['ability','escape','cancel'].includes(mode)){actor.cd=.14;actor._af285R=Infinity;}
    const targets=(['ability','escape','cancel'].includes(mode)?[.103,.164,.25,.29]:(clean?[.061,.25,.29,.32]:[.032,.050,.069,.080])).map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    if(mode==='portal')for(const t of targets)t.lane=(lane+1)%3;
    const ally=make('af37_kilicli_asker',team,lane,x-dir*.09,6);
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.05,7);
    if(mode==='shield'){for(const t of targets){t.absorb=999;t.absorbUntil=25;}}
    if(mode==='kill')targets[0].hp=1;
    units=clean?[actor,targets[0]]:[actor,...targets,ally,other];g={actor,targets,ally,other,mode,hits:[],errors:window.__arenaForgeTickErrors||0};
    elapsed=9;draw(.016);elapsed=10;last=performance.now();lastPresentedFrame=last;return {actor:status(actor),ally:status(ally),targets:targets.map(status),other:status(other)};
  },
  step(){stop();pose=[];frameRings=[];frameWards=[];impacts=[];oldImpacts=[];solid=[];basic=[];shared=[];enemyClock=0;eventClock=0;
    if(['cancel','escape'].includes(g.mode)&&g.actor._af285S===1&&!g.cancelled){if(g.mode==='cancel')g.actor.stunUntil=elapsed+12;else for(const t of g.targets)t.lane=(g.actor.lane+1)%3;g.cancelled=true;}
    tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),f=af285Fx.find(f=>f.card===id&&f.k==='ability_burst');
    const st=u._af321,tip=st?.K&&st?.V?AF321.tipPoint(st.K,st.M,st.V):null;
    const tipReach=tip&&u._vis?Math.abs(tip[0]-u._vis.x)/u._vis.px:null;
    const q=st?.P?.m02Guard;let shieldGrip=null,plateAngle=null;
    if(q&&st.K.rig.shd){const S=st.K.rig.shd.h,b=S==='R'?12:11,k=S==='R'?6:4,h=st.K.rig['h'+S],M=st.M;
      const ax=(o)=>[M[o]*h[0]+M[o+2]*h[1]+M[o+4],M[o+1]*h[0]+M[o+3]*h[1]+M[o+5]];
      const a=ax(b*6),c=ax(k*6);shieldGrip=Math.hypot(a[0]-c[0],a[1]-c[1]);plateAngle=Math.atan2(M[b*6+1],M[b*6]);
    }
    const victimReacts=g.targets.map(v=>v.hp>0&&v._af321?.P?.m02React||false);
    return {pose:pose.slice(),basic:basic.slice(),shared:shared.slice(),actorHits:actorHits.slice(),solid:solid.slice(),impacts:impacts.slice(),oldImpacts:oldImpacts.slice(),
      sheet:af285Fx.filter(z=>z.k==='sheetfx'&&z.card===id).map(z=>[z.t0,z.life,z.x0,z.x1,z.lane,z.team,z.a,z.b]),
      wards:frameWards.slice(),rings:frameRings.slice(),tipReach,guard:q??null,shieldGrip,plateAngle,victimReacts,fallen:fallenUnits.length,t:elapsed,phase:P?.s||0,p:P?.p||0,ward:u._af285Ward||0,
      event:f?{t:f.t0,life:f.life,x0:f.x0,x1:f.x1}:null,hits:g.hits.slice(),portal:[af327Own(af327S).slice(),af327FoePortal(af327S).slice()],actor:status(u),ally:status(g.ally),
      targets:g.targets.map(status),other:status(g.other),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  flagged(){
    const {actor,ally,other,targets}=g;const end=elapsed+2;
    af327Shield(ally,8,2);
    other.immuneUntil=end;
    targets[0].slowUntil=end;targets[1]._af327BuffUntil=end;targets[2]._af327BuffColor='#ffcf62';targets[2]._af327BuffUntil=end;targets[3].growUntil=end;
    uAuditRender();
  },
  consume(){
    const t=g.actor,a=g.ally;
    // Controlled verification: enter the normal live damage path, not a fake cue.
    af327DealDamage(t,80,{team:t.team==='ally'?'enemy':'ally',kind:'spell'});
  },
  source(){
    const map=(defs)=>Object.entries(defs).map(([k,f])=>({k,empty:typeof f==='function'&&f.toString().split(' ').join('').endsWith('{}'),shape:typeof f==='function'&&['stroke(','ellipse(','lineTo('].some(x=>f.toString().includes(x))}));
    return {cue:map(AF285_CUE),vfx:map(AF285_VFX),disabled:window.__AFP297RemovedFx};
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
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310TankQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310TankQA.begin());await page.waitForFunction(()=>window.af310TankQA.ready(),{},{timeout:60000});
  const source=await page.evaluate(()=>window.af310TankQA.source());
  for(const [width,team,lane,mode] of [[740,'ally',1,'normal'],[800,'enemy',1,'normal'],[740,'ally',0,'normal'],[800,'enemy',2,'normal'],[740,'ally',1,'shield'],[740,'enemy',1,'kill'],[740,'ally',1,'other'],[740,'ally',1,'ability'],[740,'ally',1,'tank'],[740,'ally',1,'cancel'],[740,'ally',1,'escape']]){
   if((process.env.ONE&&results.length)||(process.env.CLEAN&&results.length===2))break;
   await page.setViewportSize({width,height:360});
   const init=await page.evaluate(a=>window.af310TankQA.setup(...a),[team,lane,mode,!!process.env.CLEAN]);
   let trace=[];
   if(!process.env.QA_NOSHOT&&mode==='normal'&&lane===1){
    for(let i=0;i<28;i++){
     trace.push(await page.evaluate(()=>window.af310TankQA.step()));
     if(i>=0&&i<=25)await page.screenshot({path:path.join(out,team+'-'+i+'.png')});
    }
   }
   trace.push(...await page.evaluate(n=>window.af310TankQA.steps(n),64-trace.length));
   results.push({team,width,lane,mode,trace,init});
   fs.writeFileSync(path.join(out,'results.json'),JSON.stringify({source,results},null,2));
   console.log(team,width,lane,mode,trace.flatMap(t=>t.basic).length,trace.flatMap(t=>t.shared).length,trace.at(-1).actorHits.length);
  }
  assert.deepEqual(errors,[]);
  fs.writeFileSync(path.join(out,'results.json'),JSON.stringify({source,results},null,2));
  console.log('ACTUAL COMBAT AND CONTROLLED STATUS VISUALS',variant);
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
