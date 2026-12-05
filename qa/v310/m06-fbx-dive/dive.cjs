'use strict';
// Controlled real-engine M06 battle and atlas capture.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='cloud-evidence',arenaArt=null,layout=null]=process.argv.slice(2);
const portalEdge=layout==='portal';
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310CloudQA=(()=>{
 const id='afn_bulut_dalgici';let g=null;
 const text=af285Text;
 af285Text=function(x,y,txt,...args){if(g&&txt==='BULUT DALIŞI')g.label={x,y,ownerX:af285Pos(g.actor).x,ownerY:af285Pos(g.actor).y};return text.call(this,x,y,txt,...args);};
 let fbPose=[];const paint=ctx.drawImage;
 ctx.drawImage=function(image,sx,sy,...args){
   const result=paint.call(this,image,sx,sy,...args);
   if(g&&typeof af310CloudImage!=='undefined'&&image===af310CloudImage&&this.globalAlpha>0){
     const matrix=this.getTransform();
     g.atlasFrames.push({frame:sx/128+sy/128*4,x:matrix.e/DPR,y:matrix.f/DPR,flip:matrix.a<0,alpha:this.globalAlpha});
   }
   if(g&&image?.naturalWidth===1088&&image?.naturalHeight===816&&args[0]===136){const m=this.getTransform();fbPose.push({cell:sx/136+8*sy/136,x:m.e,y:m.f,d:Math.sign(m.a)});}
   return result;
 };
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 const dmg=af285Dmg;
 af285Dmg=function(u,v,amount,...args){const before=v.hp,ret=dmg.call(this,u,v,amount,...args);
   if(g&&u===g.actor)g.hits.push({uid:v.uid,before,after:v.hp,t:elapsed,amount,actorX:u.x,targetX:v.x,atk:u.atk,lane:v.lane});return ret;};
 function make(card,team,lane,x,uid){
   const s=heroStats(card),hp=uid===1||uid===6?s.hp:10000;
   return {uid,team,lane,x,hp,maxHp:hp,speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,
     phase:0,heroType:card,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
     facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
 }
 function status(u){return {uid:u.uid,x:u.x,hp:u.hp,dr:u.dr||0,drUntil:u.drUntil||0,absorb:u.absorb||0,absorbUntil:u.absorbUntil||0};}
 return {
  begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');},
  ready(art){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true&&(!art||AFP295_STATE.activeKey===art);},
  setup(team,lane,portalEdge){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
    let seed=0x310004;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=portalEdge ? .5-dir*.465 : .5;
    const actor=make(id,team,lane,x,1);
    const targets=[.20,.24,.27,.30,.44].map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    for(const v of targets){v.hp=10000;v.maxHp=10000;}
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.24,8);
    units=[actor,...targets,other];g={actor,targets,other,hits:[],events:[],airProbe:null,atlasFrames:[],errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {actor:status(actor),atk:actor.atk,kind:af320Resolve(actor).kind,atlas:window.AFNewMinions.has(id),targets:targets.map(status),other:status(other)};
  },
  step(){stop();g.label=null;g.atlasFrames=[];fbPose=[];enemyClock=0;eventClock=0;tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),v=u._vis;
    const air=(u._af285AirUntil||0)>elapsed;
    if(air&&!g.airProbe){const before=u.hp;const actual=af327DealDamage(u,9,{team:g.targets[0].team,source:g.targets[0],kind:'af285Physical',color:'#fff'});g.airProbe={before,after:u.hp,actual,hidden:af264Hidden(u),hittable:af285Hittable(u)};}
    for(const f of af285Fx.filter(f=>f.card===id))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,a:f.a,b:f.b,lib:f.k==='lib'?AF285_LIBKEYS[Math.floor(f.a)]:null});
    return {fbPose:fbPose.slice(),t:elapsed,phase:P?.s||0,p:P?.p||0,poseDY:P?.pose.dy||0,travel:u._af285C?.data.travel||null,
      vis:v?{x:v.x,y:v.y,px:v.px,ground:laneY(u.lane,laneX(u.x))}:null,
      label:g.label,atlasFrames:g.atlasFrames.slice(),air,airProbe:g.airProbe,hittable:af285Hittable(u),hits:g.hits.slice(),events:g.events.slice(),actor:status(u),targets:g.targets.map(status),other:status(g.other),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  frame(){const a=document.createElement('canvas');a.width=innerWidth;a.height=innerHeight;
      a.getContext('2d').drawImage(ctx.canvas,0,0,a.width,a.height);return a.toDataURL('image/jpeg',.86);},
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
  await page.addInitScript(()=>{
   localStorage.setItem('afpFtueOffV1','1');
   let seed=0x310006;
   Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  });
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310CloudQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310CloudQA.begin());await page.waitForFunction((art)=>window.af310CloudQA.ready(art),arenaArt,{timeout:60000});
  for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
   await page.setViewportSize({width,height:360});
   for(const team of ['ally','enemy']){
    const label=width+'-'+team+'-'+lane,init=await page.evaluate(({team,lane,portalEdge})=>window.af310CloudQA.setup(team,lane,portalEdge),{team,lane,portalEdge});
    await page.waitForFunction((art)=>window.af310CloudQA.ready(art),arenaArt,{timeout:60000});
    const trace=[],seen=new Set();
    const motion=!portalEdge&&width===740&&lane===1,motionDir=path.join(out,'motion',team);
    if(motion)fs.mkdirSync(motionDir,{recursive:true});
    for(let i=0;i<160;i++){
     const capture=process.env.CAPTURE!=='0'&&motion&&i<=49;
     const [row,jpg]=await page.evaluate(c=>{const q=window.af310CloudQA,h=q.step();return [h,c?q.frame():null];},capture);trace.push(row);
     if(jpg)fs.writeFileSync(path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(jpg.split(',')[1],'base64'));
     const key=i===0?'start':row.phase===1&&row.p>.5?'wind':row.phase===2?(row.p<.3?'takeoff':row.p<.7?'air':'descent'):row.phase===3?(row.p<.3?'impact':'recover'):row.hits.length&&row.phase===0?'landed':null;
     if(jpg&&key&&!seen.has(key)){seen.add(key);fs.copyFileSync(path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),path.join(out,label+'-'+key+'.jpg'));}
     if(key==='landed'&&row.events.every(e=>row.t>=e.t+e.life))break;
    }
    results.push({label,init,trace,errors:errors.slice()});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   }
  }
  assert.equal(results.length,8);
  for(const r of results){
   const hit=r.trace.find(x=>x.hits.length),last=r.trace.at(-1),air=r.trace.filter(x=>x.air);
   assert.ok(hit&&hit.hits.length===1,r.label+' missing single actual dive hit');
   assert.ok(air.length>=5&&air.every(x=>!x.hittable),r.label+' airborne targetability');
   const probe=air.find(x=>x.airProbe)?.airProbe;
   assert.ok(probe&&probe.before===probe.after&&probe.actual===0&&probe.hidden&&!probe.hittable,r.label+' airborne damage immunity');
   assert.ok(air.some(x=>x.poseDY<-.5),r.label+' missing air pose');
   assert.ok(!hit.air&&hit.hittable,r.label+' landing targetability');
   assert.ok(Math.abs(hit.actor.x-r.init.actor.x)>.05&&Math.abs(hit.actor.x-r.init.actor.x)<=.25,r.label+' dive movement');
   assert.ok(hit.hits.every(h=>h.before>h.after&&Math.abs(h.amount-h.atk*1.15)<1e-6),r.label+' invalid damage');
   assert.equal(last.other.hp,r.init.other.hp);
   for(let i=1;i<last.targets.length;i++)assert.equal(last.targets[i].hp,r.init.targets[i].hp);
   assert.ok(last.events.some(e=>e.k==='shadow_dash')&&last.events.filter(e=>e.k==='ability_burst').length===2,r.label+' missing original cues');
   assert.ok(r.trace.every(x=>x.errors===0));assert.deepEqual(r.errors,[]);
   console.log('M06_CLOUD',r.label,JSON.stringify({hit:hit.hits,airTicks:air.length,probe,events:last.events,position:hit.actor.x}));
  }
  console.log('M06_CLOUD_BASELINE_PASS; visual review required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
