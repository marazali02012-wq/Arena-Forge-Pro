'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,candidate,out='archer-spacing-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310ArcherQA=(()=>{
  const id='af37_orman_okcu';
  let g=null;
  const origDrawShot=af321DrawShot;
  af321DrawShot=function(p,x0,y0,tx,ty,s,...rest){
    if(g&&g.squad.includes(p.u)&&p.kind==='arrow'&&!g.shotRefs.has(p)){
      g.shotRefs.add(p);const v=p.u._vis;
      g.launches.push({actor:g.squad.indexOf(p.u),time:elapsed,x0,y0,mx:v?.muzzleX??null,my:v?.muzzleY??null,bodyX:v?.x??null,physicalX:laneX(p.u.x),fallbackY:laneY(p.u.lane,laneX(p.u.x))-af320ChestY(p.u),ox:p.ox||0,oy:p.oy||0,progress:s});
    }
    return origDrawShot.call(this,p,x0,y0,tx,ty,s,...rest);
  };
  const stroke=CanvasRenderingContext2D.prototype.stroke;
  CanvasRenderingContext2D.prototype.stroke=function(...args){
    const result=stroke.apply(this,args);
    if(g&&this.strokeStyle==='#ffb23b')g.goldStrokes++;
    return result;
  };
  const originalDmg=af285Dmg,originalHit=af323ApplyHit;
  af285Dmg=function(u,v,amount,...args){
    const before=v.hp,ret=originalDmg.call(this,u,v,amount,...args);
    if(g&&g.squad.includes(u))g.hits.push({kind:'skill',actor:g.squad.indexOf(u),time:elapsed,before,after:v.hp,range:Math.abs(u.x-v.x),raw:amount,atk:u.atk});
    return ret;
  };
  af323ApplyHit=function(u,v,...args){
    const before=v.hp,ret=originalHit.call(this,u,v,...args);
    if(g&&g.squad.includes(u))g.hits.push({kind:'basic',actor:g.squad.indexOf(u),time:elapsed,before,after:v.hp,range:Math.abs(u.x-v.x)});
    return ret;
  };
  const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
  return {
    begin(){
      window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
      try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      stop();if(!playing)throw Error('no engine');
    },
    ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
    setup(team,lane){
      stop();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
      let seed=0x310003; Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
      enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310001;
      af330State=0x310001;af285ResetBattleEffects();af323Shots=[];af323Resolved=[];shots=[];particles=[];combatTexts=[];fallenUnits=[];units=[];
      const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally';
      const xs=af214SquadPlacement(id,lane,team==='ally'?.25:.75,team);
      if(!xs||xs.length!==2)throw Error('real archer squad placement failed');
      const s=heroStats(id),squad=af214SpawnSquad(id,team,lane,xs,s,s.level);
      // Keep the real squad and normal attack logic. Only the target is a durable dummy.
      const t=heroStats('af37_agir_zirhli'),target={uid:900,team:foe,lane,x:team==='ally'?.70:.30,hp:10000,maxHp:10000,
        speed:0,atk:t.atk,mass:t.mass,power:t.power,cd:1e6,attackPeriod:t.period,phase:0,
        heroType:'af37_agir_zirhli',level:t.level,isRoster:true,isHero:false,dots:{},_af285R:Infinity};
      units.push(target);
      squad[0]._af285R=10;squad[1]._af285R=Infinity;
      g={squad,target,hits:[],events:[],goldStrokes:0,shotRefs:new WeakSet(),launches:[],errors:window.__arenaForgeTickErrors||0};
      last=performance.now();lastPresentedFrame=last;
      return {xs,stats:{hp:s.hp,atk:s.atk},squad:squad.map(u=>({hp:u.hp,atk:u.atk,x:u.x})),target:target.x};
    },
    step(){
      stop();enemyClock=0;eventClock=0;tick(last+40);stop();
      for(const f of af285Fx.filter(f=>f.card===id&&f.k==='scout_arrow'))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,t:f.t0,life:f.life,x:f.x0});
      return {t:elapsed,hp:g.target.hp,slowUntil:g.target.slowUntil||0,slowGate:g.target._af285ArrowSlow||0,positions:g.squad.map(u=>u.x),hits:g.hits.slice(),events:g.events.slice(),goldStrokes:g.goldStrokes,
        launches:g.launches.slice(),phases:g.squad.map(u=>u._af285S||0),vis:g.squad.map(u=>u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null),
        errors:(window.__arenaForgeTickErrors||0)-g.errors};
    },
    stopNewAttacks(){for(const u of g.squad){u.cd=1e6;u._af285R=Infinity;}},
    end(){stop();g=null;playing=false;}
  };
})();
`;
function prepare(p){const s=fs.readFileSync(p,'utf8');assert.equal(s.split(marker).length,2);return s.replace(marker,probe+marker);}
async function main(){
 const variants={original:prepare(source),candidate:prepare(candidate)};
 const server=createServer((req,res)=>{const s=variants[req.url.slice(1)];if(!s){res.writeHead(404);return res.end();}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(s);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const results={};
 try{
  browser=await chromium.launch({args:['--no-sandbox']});
  for(const variant of ['original','candidate']){
   const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
   page.on('pageerror',e=>errors.push(String(e)));
   page.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text());});
   await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
   await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
   await page.goto('http://127.0.0.1:'+server.address().port+'/'+variant,{waitUntil:'load',timeout:120000});
   await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310ArcherQA,{},{timeout:90000});
   const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
   await page.evaluate(()=>window.af310ArcherQA.begin());await page.waitForFunction(()=>window.af310ArcherQA.ready(),{},{timeout:60000});
   results[variant]=[];
   for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
    await page.setViewportSize({width,height:360});
    for(const team of ['ally','enemy']){
     const label=variant+'-'+width+'-'+team+'-'+lane;
     const init=await page.evaluate(({team,lane})=>window.af310ArcherQA.setup(team,lane),{team,lane});
     const trace=[];let lastHits=0,lastEvents=0,firstWind=false,slowDeadline=0,seenSkill=false,seenBasic=false,draining=false;
     const motion=width===740&&lane===1;
     const motionDir=path.join(out,'motion',variant,team);
     if(motion)fs.mkdirSync(motionDir,{recursive:true});
     for(let i=0;i<350;i++){
      const row=await page.evaluate(()=>window.af310ArcherQA.step());trace.push(row);
      if(motion)await page.screenshot({path:path.join(motionDir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:85,timeout:20000});
      let name=null;
      if(i===0)name='start';
      else if(row.events.length>lastEvents)name='skill-'+row.events.length;
      else if(!seenSkill&&row.hits.some(h=>h.kind==='skill')){seenSkill=true;name='freeze-impact';}
      else if(!seenBasic&&row.hits.some(h=>h.kind==='basic')){seenBasic=true;name='first-hit';}
      else if(!firstWind&&row.phases.some(x=>x===1)){firstWind=true;name='wind';}
      if(name)await page.screenshot({path:path.join(out,label+'-'+name+'.png'),timeout:20000});
      lastEvents=row.events.length;lastHits=row.hits.length;
      if(row.slowUntil>row.t)slowDeadline=Math.max(slowDeadline,row.slowUntil);
      if(!draining&&row.hits.some(h=>h.kind==='skill'&&h.after<h.before)&&row.hits.some(h=>h.kind==='basic'&&h.after<h.before)){await page.evaluate(()=>window.af310ArcherQA.stopNewAttacks());draining=true;}
      if(draining&&slowDeadline&&row.t>slowDeadline+.04&&row.slowUntil<=row.t){await page.screenshot({path:path.join(out,label+'-slow-expired.png')});break;}
     }
     const rec={label,init,trace,errors:errors.slice()};results[variant].push(rec);
     fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
     console.log(label,JSON.stringify({hits:trace.at(-1).hits,events:trace.at(-1).events,errors}));
    }
   }
   await page.evaluate(()=>window.af310ArcherQA.end());await page.close();
  }
  for(const variant of ['original','candidate'])assert.equal(results[variant].length,8);
  for(const b of [...results.original,...results.candidate]){
   const y=b.trace.at(-1),skill=y.hits.find(h=>h.kind==='skill'&&h.after<h.before),basic=y.hits.find(h=>h.kind==='basic'&&h.after<h.before);
   assert.equal(b.init.squad.length,2);
   assert.ok(basic,b.label+' no basic projectile damage');
   assert.ok(skill,b.label+' no freezing arrow damage');
   assert.ok(Math.abs(skill.raw-skill.atk*.70)<1e-6,b.label+' incorrect special coefficient');
   assert.ok(skill.range<=.31,b.label+' special out of range');
   const slow=b.trace.find(r=>r.slowUntil>r.t);
   assert.ok(slow,b.label+' no slow status');
   assert.ok(Math.abs(slow.slowUntil-skill.time-1.7)<1e-6,b.label+' incorrect slow duration');
   const basicRefresh=b.trace.find(r=>Math.abs(r.t-basic.time)<1e-6);
   assert.ok(basicRefresh&&Math.abs(basicRefresh.slowUntil-basic.time-.85)<1e-6,b.label+' normal arrow slow refresh mismatch');
   assert.ok(y.t>Math.max(...b.trace.map(r=>r.slowUntil))&&y.slowUntil<=y.t,b.label+' slow did not expire after final arrow');
   assert.ok(y.events.length>=1,b.label+' missing scout_arrow event');
   assert.ok(b.trace.some(t=>t.vis.every(v=>v&&v.px>0)),b.label+' no sprite footprint');
   assert.ok(b.trace.some(t=>t.positions.some((x,i)=>Math.abs(x-b.init.squad[i].x)>.01)),b.label+' no movement');
   assert.ok(b.trace.every(t=>t.errors===0));assert.deepEqual(b.errors,[]);
   console.log(b.label,JSON.stringify({basic,skill,slowUntil:slow.slowUntil,expiry:y.t,events:y.events}));
  }
  const mechanical=r=>({t:r.t,hp:r.hp,slowUntil:r.slowUntil,slowGate:r.slowGate,positions:r.positions,hits:r.hits,events:r.events.map(e=>({t:e.t,life:e.life,x:e.x})),phases:r.phases,errors:r.errors});
  for(let i=0;i<8;i++){
   const a=results.original[i],b=results.candidate[i];
   assert.deepEqual(a.init,b.init,b.label+' initial state');
   assert.deepEqual(a.trace.map(mechanical),b.trace.map(mechanical),b.label+' simulation changed');
   const gap=r=>r.vis.every(v=>v&&v.px>0)?Math.abs(r.vis[0].x-r.vis[1].x):Infinity;
   const crowded=a.trace.map((r,i)=>[r,i]).filter(([r])=>gap(r)<r.vis[0].px*.15);
   assert.ok(crowded.length,b.label+' no crowded fixture');
   const baseMin=Math.min(...crowded.map(([r])=>gap(r)));
   const candidateMin=Math.min(...crowded.map(([,j])=>gap(b.trace[j])));
   console.log('M03_SPACING',b.label,JSON.stringify({baseMin,candidateMin,crowdedFrames:crowded.length}));
   assert.ok(candidateMin>baseMin+10,b.label+' insufficient render-only separation');
  }
  for(let j=0;j<8;j++){
   const a=results.original[j],b=results.candidate[j],p=a.trace.at(-1).launches,q=b.trace.at(-1).launches;
   assert.ok(p.length>0&&p.length===q.length,b.label+' launch count mismatch');
   for(let i=0;i<p.length;i++){
    const x=p[i],y=q[i];
    assert.equal(x.actor,y.actor);assert.equal(x.time,y.time);assert.equal(x.progress,y.progress);
    assert.ok([x.x0,x.y0,x.bodyX,y.x0,y.y0,y.bodyX].every(Number.isFinite));
    const bodyShift=y.bodyX-x.bodyX,arrowShift=y.x0-x.x0;
    const relativeError=Math.hypot(arrowShift-bodyShift,y.y0-x.y0);
    assert.ok(Math.abs(bodyShift)>10,b.label+' no shifted shooter');
    assert.ok(relativeError<2,b.label+' original relative launch drift '+relativeError);
    console.log('M03_PAIRED_ARROW_ORIGIN',b.label,JSON.stringify({actor:x.actor,bodyShift,arrowShift,relativeError,realMuzzle:x.mx!==null&&y.mx!==null}));
   }
  }
  console.log('ARCHER_V3_MECHANICS_SPACING_AND_LEGACY_ORIGIN_PASS; visual review required');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
