'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='archer-slow-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.af310ArcherQA=(()=>{
  const id='af37_orman_okcu';
  let g=null;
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
      g={squad,target,hits:[],events:[],goldStrokes:0,errors:window.__arenaForgeTickErrors||0};
      last=performance.now();lastPresentedFrame=last;
      return {xs,stats:{hp:s.hp,atk:s.atk},squad:squad.map(u=>({hp:u.hp,atk:u.atk,x:u.x})),target:target.x};
    },
    step(){
      stop();enemyClock=0;eventClock=0;tick(last+40);stop();
      for(const f of af285Fx.filter(f=>f.card===id&&f.k==='scout_arrow'))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,t:f.t0,life:f.life,x:f.x0});
      return {t:elapsed,hp:g.target.hp,slowUntil:g.target.slowUntil||0,slowGate:g.target._af285ArrowSlow||0,positions:g.squad.map(u=>u.x),hits:g.hits.slice(),events:g.events.slice(),goldStrokes:g.goldStrokes,
        phases:g.squad.map(u=>u._af285S||0),vis:g.squad.map(u=>u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null),
        errors:(window.__arenaForgeTickErrors||0)-g.errors};
    },
    isolateTarget(clearSlow){
      // QA only: preserve the status produced by the actual special impact, remove
      // attackers and reset the target to identical open-lane marching geometry.
      units=[g.target];af323Shots=[];af323Resolved=[];shots=[];
      const u=g.target;
      u.x=.5;u.speed=u.team==='ally'?.05:-.05;u.cd=1e6;u._af285R=Infinity;
      if(clearSlow)u.slowUntil=0;
      return {t:elapsed,x:u.x,slowUntil:u.slowUntil||0,speed:u.speed};
    },
    targetState(){return {t:elapsed,x:g.target.x,slowUntil:g.target.slowUntil||0,speed:g.target.speed,errors:(window.__arenaForgeTickErrors||0)-g.errors};},
    stopNewAttacks(){for(const u of g.squad){u.cd=1e6;u._af285R=Infinity;}},
    end(){stop();g=null;playing=false;}
  };
})();
`;
function prepare(p){const s=fs.readFileSync(p,'utf8');assert.equal(s.split(marker).length,2);return s.replace(marker,probe+marker);}
async function main(){
 const variants={original:prepare(source)};
 const server=createServer((req,res)=>{const s=variants[req.url.slice(1)];if(!s){res.writeHead(404);return res.end();}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(s);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;const results={};
 try{
  browser=await chromium.launch({args:['--no-sandbox']});
  for(const variant of ['original']){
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
     const trials={};
     for(const clearSlow of [false,true]){
      const init=await page.evaluate(({team,lane})=>window.af310ArcherQA.setup(team,lane),{team,lane});
      let skill=null;
      for(let i=0;i<250;i++){
       const r=await page.evaluate(()=>window.af310ArcherQA.step());
       skill=r.hits.find(h=>h.kind==='skill'&&h.after<h.before);
       if(skill){assert.ok(Math.abs(r.slowUntil-skill.time-1.7)<1e-6);break;}
      }
      assert.ok(skill,label+' no actual special impact');
      const initial=await page.evaluate(c=>window.af310ArcherQA.isolateTarget(c),clearSlow);
      const trace=[initial];
      for(let i=0;i<65;i++){
       await page.evaluate(()=>window.af310ArcherQA.step());
       trace.push(await page.evaluate(()=>window.af310ArcherQA.targetState()));
       if(i===9||i===48)await page.screenshot({path:path.join(out,label+'-'+(clearSlow?'control':'slowed')+'-'+i+'.png')});
      }
      trials[clearSlow?'control':'slowed']={init,initial,skill,trace};
     }
     const a=trials.slowed,b=trials.control;
     assert.deepEqual(a.init,b.init);
     assert.deepEqual(a.skill,b.skill);
     assert.equal(a.initial.t,b.initial.t);
     const rate=(r,i,j)=>Math.abs(r.trace[j].x-r.trace[i].x)/(r.trace[j].t-r.trace[i].t);
     assert.ok(a.trace[10].t<a.initial.slowUntil);
     assert.ok(a.trace[48].t>a.initial.slowUntil);
     const control=rate(b,0,10),slowed=rate(a,0,10),restored=rate(a,48,58),controlLate=rate(b,48,58);
     assert.ok(control>0&&controlLate>0,label+' target did not move');
     assert.ok(Math.abs(slowed/control-.55)<.025,label+' actual slow ratio '+slowed/control);
     assert.ok(Math.abs(restored/controlLate-1)<.025,label+' movement not restored');
     for(const t of [a,b])assert.ok(t.trace.slice(1).every(r=>r.errors===0));
     assert.deepEqual(errors,[]);
     results[variant].push({label,trials,control,slowed,restored,controlLate,ratio:slowed/control,restoredRatio:restored/controlLate});
     fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
     console.log('M03_REAL_SLOW',label,JSON.stringify({skill:a.skill,slowRatio:slowed/control,restoredRatio:restored/controlLate,control,slowed,restored,controlLate}));
    }
   }
   await page.evaluate(()=>window.af310ArcherQA.end());await page.close();
  }
  assert.equal(results.original.length,8);
  console.log('ARCHER_ACTUAL_MOVEMENT_SLOW_PASS');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
