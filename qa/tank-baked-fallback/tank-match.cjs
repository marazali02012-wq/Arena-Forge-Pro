'use strict';
// Controlled real-engine baseline, no modifications to the tank.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='tank-evidence',variant]=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310TankQA=(()=>{
 const id='af37_agir_zirhli';let g=null;
 let textBoxes=[],damageBoxes=[],paint=[];const oldPaint=ctx.drawImage;
 ctx.drawImage=function(...a){
   if(g&&typeof afTank2DBaked!=='undefined'&&a[0]===afTank2DBaked)paint.push(a[1]/a[3]+4*a[2]/a[4]);
   return oldPaint.apply(this,a);
 };
 const priorHit=af323ApplyHit;
 af323ApplyHit=function(u,v,...a){const hp=v.hp,r=priorHit.call(this,u,v,...a);if(g&&u===g.actor)g.basic.push({elapsed,hp,after:v.hp,uid:v.uid});return r;};
 
 const previousFill=ctx.fillText;
 ctx.fillText=function(t,x,y,...a){
  if(g&&this.globalAlpha>.18&&(t==='ÇELİK SİPER'||/^[+−-][0-9]{1,5}$/.test(String(t)))){
   const m=this.measureText(t),p=t==='ÇELİK SİPER'?6:3;
   const q=[x-m.width*.5-p,y-m.actualBoundingBoxAscent-2,x+m.width*.5+p,y+(m.actualBoundingBoxDescent||0)+2];
   (t==='ÇELİK SİPER'?textBoxes:damageBoxes).push(q);
  }
  return previousFill.call(this,t,x,y,...a)
 };
 function clashes(){return textBoxes.filter(x=>damageBoxes.some(y=>x[0]<y[2]&&x[2]>y[0]&&x[1]<y[3]&&x[3]>y[1])).length;}
 
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const dmg=af285Dmg;
 af285Dmg=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount});return ret;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function status(u){return {uid:u.uid,x:u.x,hp:u.hp,dr:u.dr||0,drUntil:u.drUntil||0,absorb:u.absorb||0,absorbUntil:u.absorbUntil||0};}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    window.__AF321_FORCE_2D=true;try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,mode='normal'){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;let q=0x310002;Math.random=()=>{q=(Math.imul(q,1664525)+1013904223)>>>0;return q/4294967296;};
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(id,team,lane,x,1);actor.cd=.62;
    const targets=[.032,.050,.069,.080].map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    const ally=make('af37_kilicli_asker',team,lane,x-dir*.09,6);
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.05,7);
    if(mode==='shield'){targets[0].absorb=999;targets[0].absorbUntil=25;}
    if(mode==='kill')targets[0].hp=1;
    units=[actor,...targets,ally,other];g={actor,targets,ally,other,mode,hits:[],basic:[],errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;return {actor:status(actor),ally:status(ally),targets:targets.map(status),other:status(other)};
  },
  async prime(){
    draw(0);stop();
    if(typeof afTank2DBaked!=='undefined'){
      if(!afTank2DBaked)throw Error('Tank atlas did not prime on first render');
      await afTank2DBaked.decode();
    }
  },
  step(){stop();textBoxes=[];damageBoxes=[];paint=[];enemyClock=0;eventClock=0;
    if(g.mode==='cancel'&&g.actor._af285S===1&&!g.cancelled){g.actor.stunUntil=elapsed+12;g.cancelled=true;}
    tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),f=af285Fx.find(f=>f.card===id&&f.k==='steel_slam');
    const st=u._af321,tip=st?.K&&st?.V?AF321.tipPoint(st.K,st.M,st.V):null;
    const tipReach=tip&&u._vis?Math.abs(tip[0]-u._vis.x)/u._vis.px:null;
    const q=st?.P?.m02Guard;let shieldGrip=null,plateAngle=null;
    if(q&&st.K.rig.shd){const S=st.K.rig.shd.h,b=S==='R'?12:11,k=S==='R'?6:4,h=st.K.rig['h'+S],M=st.M;
      const ax=(o)=>[M[o]*h[0]+M[o+2]*h[1]+M[o+4],M[o+1]*h[0]+M[o+3]*h[1]+M[o+5]];
      const a=ax(b*6),c=ax(k*6);shieldGrip=Math.hypot(a[0]-c[0],a[1]-c[1]);plateAngle=Math.atan2(M[b*6+1],M[b*6]);
    }
    const victimReacts=g.targets.map(v=>v.hp>0&&v._af321?.P?.m02React||false);
    return {paint:paint.slice(),basic:g.basic.slice(),vis:u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null,titleClash:clashes(),tipReach,guard:q??null,shieldGrip,plateAngle,victimReacts,fallen:fallenUnits.length,t:elapsed,phase:P?.s||0,p:P?.p||0,ward:u._af285Ward||0,
      event:f?{t:f.t0,life:f.life,x0:f.x0,x1:f.x1}:null,hits:g.hits.slice(),actor:status(u),ally:status(g.ally),
      targets:g.targets.map(status),other:status(g.other),errors:(window.__arenaForgeTickErrors||0)-g.errors};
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
  browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310TankQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310TankQA.begin());await page.waitForFunction(()=>window.af310TankQA.ready(),{},{timeout:60000});
  for(const [width,lane] of (process.env.TOP==='1'?[[740,0]]:[[740,0],[740,1],[740,2],[800,1]])){
   await page.setViewportSize({width,height:360});
   for(const team of (process.env.TOP==='1'?['ally']:['ally','enemy'])){
    const label=width+'-'+team+'-'+lane,init=await page.evaluate(({team,lane})=>window.af310TankQA.setup(team,lane),{team,lane});
    await page.evaluate(()=>window.af310TankQA.prime());
   const trace=[],seen=new Set();
    const motion=process.env.RECORD==='1'&&width===740&&(lane===1||process.env.TOP==='1'),motionDir=path.join(out,'motion',team);
    if(motion)fs.mkdirSync(motionDir,{recursive:true});
    if(!motion)trace.push(...await page.evaluate(()=>window.af310TankQA.steps(124)));
    else{
     for(let i=0;i<85;i++){
      const row=await page.evaluate(()=>window.af310TankQA.step());trace.push(row);
      if(i%3===0)fs.writeFileSync(path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(await page.evaluate(()=>(document.getElementById('gameCanvas')||[...document.querySelectorAll('canvas')].sort((a,b)=>b.width-a.width)[0]).toDataURL('image/jpeg',.94).split(',')[1]),'base64'));
      if(i===0||i===11||row.event&&!seen.has('impact')){const key=i===0?'start':i===11?'wind':'impact';seen.add(key);await page.screenshot({path:path.join(out,label+'-'+key+'.png')});}
     }
     trace.push(...await page.evaluate(()=>window.af310TankQA.steps(39)));
    }
    console.log(label,'frames',trace.length,'guard',trace.filter(x=>x.guard!==null).length);
    results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   }
  }
  const negatives=[];
  for(const mode of ['shield','kill','cancel']){
    await page.evaluate(m=>window.af310TankQA.setup('ally',1,m),mode);
    const t=await page.evaluate(()=>window.af310TankQA.steps(50));negatives.push({mode,trace:t});
    if(variant==='candidate'){
      assert.ok(t.every(x=>x.errors===0));
      assert.ok(t.every(x=>!x.victimReacts[0]),mode+' fake target feedback');
      if(mode==='cancel')assert.ok(t.every(x=>!x.event&&x.hits.length===0&&x.ward===0));
      if(mode==='kill')assert.ok(t.some(x=>x.targets[0].hp===0&&x.fallen>0));
      if(mode==='shield')assert.ok(t.some(x=>x.hits.some(h=>h.uid===2&&h.before===h.after)));
    }
  }
  fs.writeFileSync(path.join(out,'negative.json'),JSON.stringify(negatives));
  assert.equal(results.length,process.env.TOP==="1"?1:8);
  for(const r of results){
   const hit=r.trace.find(x=>x.event&&x.hits.length),last=r.trace.at(-1);
   assert.ok(hit,r.label+' no skill impact');
   if(variant==='candidate'){
     assert.deepEqual(hit.victimReacts,[true,true,true,false],r.label+' intended targets');
     assert.ok(hit.guard?.[0]===0&&hit.shieldGrip<.001,r.label+' planted FBX shield missing');
     assert.ok(r.trace.filter(x=>x.t<hit.t).every(x=>x.victimReacts.every(v=>!v)),r.label+' early reaction');
     assert.ok(r.trace.some(x=>x.guard?.[2]<-16)&&r.trace.filter(x=>x.guard).every(x=>x.shieldGrip<.001),r.label+' brace has no lift or grip detached');
   }
   assert.equal(hit.hits.length,3,r.label+' expected three target cap');
   assert.ok(hit.hits.every(h=>h.before>h.after&&h.uid>=2&&h.uid<=5),r.label+' invalid damage');
   assert.equal(hit.other.hp,r.init.other.hp);
   assert.equal(hit.actor.dr,.40);assert.equal(hit.ally.dr,.22);
   assert.ok(hit.actor.absorb>0&&hit.ally.absorb>0);
   assert.ok(Math.abs(hit.ward-hit.event.t-4)<1e-6);
   assert.ok(last.t>hit.ward&&last.t>hit.actor.drUntil&&last.t>hit.ally.drUntil);
   assert.ok(r.trace.every(x=>x.errors===0));assert.deepEqual(r.errors,[]);
   console.log(r.label,JSON.stringify({hits:hit.hits,ward:hit.ward,actor:hit.actor,ally:hit.ally,expired:last.t}));
  }
  console.log('TANK_CONTROLLED_BASELINE_PASS; human visual acceptance required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
