'use strict';
// Controlled real-engine M07 underground travel, area impact and visual capture.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [html,out='earth-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310EarthQA=(()=>{
 const id='afn_toprak_yarici';let g=null;
 let fbx=[];const paint=ctx.drawImage;
 ctx.drawImage=function(image,sx,sy,...args){
   const result=paint.call(this,image,sx,sy,...args);
   const ridge=typeof af310EarthRidge!=='undefined'&&image===af310EarthRidge;
   const legacy=typeof af310EarthImage!=='undefined'&&image===af310EarthImage;
   if(g&&(ridge||legacy)&&this.globalAlpha>0){
     const transform=this.getTransform();
     g.trail.push({art:ridge?'ridge':'legacy',frame:ridge?sx/96:sx/128+sy/128*4,x:transform.e/DPR,y:transform.f/DPR,w:args[4],h:args[5],dir:Math.sign(transform.a)});
   }
   if(g&&image?.naturalWidth===640&&image?.naturalHeight===400&&args[0]===80){const m=this.getTransform();fbx.push({k:sx/80+8*sy/80,x:m.e,y:m.f,d:Math.sign(m.a)});}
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
  ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
  setup(team,lane,terrain){
    stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10; profile.battles=0; profile.worldLevel=terrain==='night'?4:1;
    let seed=0x310004;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310002;af330State=0x310002;
    af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];
    const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=.5;
    const actor=make(id,team,lane,x,1);
    const targets=[.21,.24,.27,.30,.44].map((d,i)=>make('af37_kilicli_asker',foe,lane,x+dir*d,i+2));
    for(const v of targets){v.hp=10000;v.maxHp=10000;}
    const other=make('af37_kilicli_asker',foe,(lane+1)%3,x+dir*.24,8);
    units=[actor,...targets,other];g={actor,targets,other,hits:[],events:[],trail:[],shieldProbe:null,errors:window.__arenaForgeTickErrors||0};
    last=performance.now();lastPresentedFrame=last;draw(.016);
    return {actor:status(actor),atk:actor.atk,kind:af320Resolve(actor).kind,terrain:af349ArenaKeyForCurrentMode(),atlas:window.AFNewMinions.has(id),targets:targets.map(status),other:status(other)};
  },
  step(){stop();g.trail=[];fbx=[];enemyClock=0;eventClock=0;tick(last+40);stop();
    const u=g.actor,P=af285PoseOf(u),v=u._vis;
    const buried=af264Buried(u),hittable=af285Hittable(u);
    if(buried&&!g.shieldProbe){
      const before=u.hp;
      const actual=af327DealDamage(u,9,{team:g.targets[0].team,source:g.targets[0],kind:'af285Physical',color:'#fff'});
      g.shieldProbe={before,after:u.hp,actual};
    }
    for(const f of af285Fx.filter(f=>f.card===id))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,k:f.k,t:f.t0,life:f.life,x:f.x0,a:f.a,b:f.b,lib:f.k==='lib'?AF285_LIBKEYS[Math.floor(f.a)]:null});
    return {fbx:fbx.slice(),t:elapsed,phase:P?.s||0,p:P?.p||0,poseDY:P?.pose.dy||0,travel:u._af285C?.data.travel||null,
      vis:v?{x:v.x,y:v.y,px:v.px,ground:laneY(u.lane,laneX(u.x))}:null,
      buried,hittable,shieldProbe:g.shieldProbe,trail:g.trail.slice(),hits:g.hits.slice(),events:g.events.slice(),actor:status(u),targets:g.targets.map(status),other:status(g.other),errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
  async warm(){
    const u=Object.assign({},g.actor,{team:'ally',_af285TunnelUntil:elapsed+1});
    af310EarthTravelCue(u,{s:AF285_CAST,p:.5});
    if(typeof af310EarthRidge!=='undefined'&&af310EarthRidge)await af310EarthRidge.decode();
    if(af310EarthImage)await af310EarthImage.decode();
    const art=af342GetArenaArt(af349ArenaKeyForCurrentMode());
    if(art?.image)await art.image.decode();
    draw(.016);return true;
  },
  async edge(){
    const a=g.actor,u=Object.assign({},a,{team:'ally',_af285TunnelUntil:elapsed+1}), P={s:AF285_CAST,p:.5};
    const probe=(x,p)=>{g.trail=[];af310EarthTravelCue(x,p);return g.trail.slice()};
    const cancelled=probe(u,{...P,s:AF285_IDLE});
    const expired=probe({...u,_af285TunnelUntil:elapsed},P);
    const ghost=probe({...u,_afBattleGhost:true},P);
    const enemy=probe({...u,team:'enemy'},P);
    const left=probe({...u,facingDir:-1},P),right=probe({...u,facingDir:1},P);
    let fallback=[];
    if(typeof af310EarthRidge!=='undefined'){
      const old=af310EarthRidge;
      try{
        af310EarthRidge=new Image();af310EarthRidge.src='data:image/webp;base64,broken';
        await af310EarthRidge.decode().catch(()=>{});
        probe(u,P);
        if(af310EarthImage)await af310EarthImage.decode();
        fallback=probe(u,P);
      }finally{af310EarthRidge=old;}
    }
    const realCancelled=(()=>{
      a._af285S=AF285_CAST; a._af285A=elapsed-.2; a._af285B=elapsed+.43; a._af285TunnelUntil=elapsed+.43;
      const before=!!af285PoseOf(a);
      af285Cancel(a,AF285_DEFS[id],'qa-interrupt');
      g.trail=[];draw(.016);return {before,poseAfter:!!af285PoseOf(a),renders:g.trail.length};})();
    return {cancelled,expired,ghost,enemy,left,right,fallback,realCancelled};
  },
  async fast(){
    const trace=[];
    for(let i=0;i<160;i++){
      const t=this.step();trace.push(t);
      if(t.hits.length&&t.phase===0&&t.events.every(e=>t.t>=e.t+e.life))break;
      if((i%6)===5)await new Promise(r=>setTimeout(r,0));
    }
    return trace;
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
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310EarthQA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>window.af310EarthQA.begin());await page.waitForFunction(()=>window.af310EarthQA.ready(),{},{timeout:60000});
  for(const terrain of ['plain','night'])for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
   await page.setViewportSize({width,height:360});
   for(const team of ['ally','enemy']){
    const label=terrain+'-'+width+'-'+team+'-'+lane,init=await page.evaluate(({team,lane,terrain})=>window.af310EarthQA.setup(team,lane,terrain),{team,lane,terrain});
    await page.evaluate(()=>window.af310EarthQA.warm());
    assert.equal(init.terrain,terrain==='night'?'aftower3':'aftower0');
    await page.waitForFunction(()=>window.af310EarthQA.ready(),{},{timeout:60000});
    const trace=[],seen=new Set();
    const motion=width===740&&lane===1&&team==='ally',motionDir=path.join(out,'motion',terrain);
    if(motion)fs.mkdirSync(motionDir,{recursive:true});
    if(process.env.CAPTURE==='0')trace.push(...await page.evaluate(()=>window.af310EarthQA.fast()));
    else for(let i=0;i<160;i++){
     const capture=process.env.CAPTURE!=='0'&&motion&&i<=53;
     const [row,jpg]=await page.evaluate(c=>{const q=window.af310EarthQA,h=q.step();return [h,c?q.frame():null];},capture);
     trace.push(row);
     if(jpg)fs.writeFileSync(path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),Buffer.from(jpg.split(',')[1],'base64'));
     const key=i===0?'start':row.phase===1&&row.p>.5?'wind':row.phase===2?(row.p<.3?'bury':row.p<.7?'travel':'approach'):row.phase===3?(row.p<.3?'impact':'recover'):row.hits.length&&row.phase===0?'emerged':null;
     if(jpg&&key&&!seen.has(key)){seen.add(key);fs.copyFileSync(path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),path.join(out,label+'-'+key+'.jpg'));}
     if(key==='emerged'&&row.events.every(e=>row.t>=e.t+e.life))break;
    }
    const edge=await page.evaluate(()=>window.af310EarthQA.edge());results.push({label,init,trace,edge,errors:errors.slice()});fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
   }
  }
  assert.equal(results.length,16);
  for(const r of results){
   const hit=r.trace.find(x=>x.hits.length),last=r.trace.at(-1),air=r.trace.filter(x=>x.phase===2&&x.travel);
   assert.ok(hit&&hit.hits.length>=2,r.label+' no actual area damage');
   assert.ok(air.length>=5,r.label+' no travel');
   assert.ok(r.trace.some(x=>x.phase===1)&&r.trace.some(x=>x.phase===3),r.label+' missing phases');
   const travel=air[0].travel;
   assert.ok(Math.abs(travel.to-travel.from)>.08&&Math.abs(travel.to-travel.from)<=.26+1e-6,r.label+' travel distance');
   assert.ok(Math.abs(travel.end-travel.start-.63)<1e-6);
   assert.ok(air.some(x=>x.buried)&&air.filter(x=>x.buried).every(x=>!x.hittable),r.label+' underground targetability');
   assert.ok(!hit.buried&&hit.hittable,r.label+' missing targetability after emergence');
   const shield=air.find(row=>row.shieldProbe)?.shieldProbe;
   assert.ok(shield&&shield.before===shield.after&&shield.actual===0,r.label+' underground damage gate');
   assert.ok(hit.hits.length<=5&&hit.hits.every(h=>h.before>h.after&&Math.abs(h.actorX-h.targetX)<=.094+1e-6&&Math.abs(h.amount-h.atk*.97)<1e-6),r.label+' invalid landing damage');
   assert.equal(last.other.hp,r.init.other.hp);
   assert.equal(last.targets[4].hp,r.init.targets[4].hp);
   assert.ok(last.events.some(e=>e.lib==='fx_302_earth'),r.label+' missing earth atlas event');
   assert.ok(last.events.some(e=>e.k==='tunnel_dirt'),r.label+' missing trail event');
   assert.ok(r.trace.every(x=>x.errors===0));assert.deepEqual(r.errors,[]);
   assert.ok(r.trace.every(row=>row.trail.length<=1&&row.trail.every(t=>row.buried&&r.label.includes('-ally-'))),r.label+' leaked trail');
   assert.equal(r.edge.left.length,1);assert.equal(r.edge.right.length,1);
   assert.equal(r.edge.left[0].dir,-r.edge.right[0].dir);assert.deepEqual(r.edge.realCancelled,{before:true,poseAfter:false,renders:0});
   for(const key of ['cancelled','expired','ghost','enemy'])assert.equal(r.edge[key].length,0);
   const kind=process.env.RIDGE==='0'?'legacy':'ridge';
   assert.equal(r.edge.left[0].art,kind);assert.equal(r.edge.right[0].art,kind);
   if(kind==='ridge'){assert.equal(r.edge.fallback.length,1);assert.equal(r.edge.fallback[0].art,'legacy');}
   if(r.label.includes('-ally-')){
     const draws=air.flatMap(x=>x.trail);
     assert.ok(draws.length>=15&&draws.every(x=>x.art===kind),r.label+' missing or stale atlas');
     assert.equal(new Set(draws.map(x=>x.frame)).size,8);
   }else assert.ok(!r.trace.some(x=>x.trail.length));
   console.log('M07_EARTH',r.label,JSON.stringify({atlas:r.init.atlas,kind:r.init.kind,travel,hits:hit.hits,buriedTicks:air.filter(x=>x.buried).length}));
  }
  console.log('M07_EARTH_BASELINE_PASS; visual review required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
