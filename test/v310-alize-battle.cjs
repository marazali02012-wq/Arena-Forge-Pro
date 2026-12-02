'use strict';
// Isolated offline combat fixture, real engine tick and canvas. Not normal matchmaking.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {createServer}=require('node:http');
const {chromium}=require('playwright');
const [basePath,candidatePath,out='alize-battle-evidence']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe = `
window.af310AlizeQA=(()=>{
  let fixture=null;
  const originalDmg=af285Dmg;
  af285Dmg=function(u,v,amount,...args){
    const before=v?.hp,actual=originalDmg.call(this,u,v,amount,...args);
    if(fixture&&u===fixture.actor)fixture.damage.push({target:v.uid,amount,before,after:v.hp,actual,t:elapsed});
    return actual;
  };
  const originalDraw=CanvasRenderingContext2D.prototype.drawImage;
  CanvasRenderingContext2D.prototype.drawImage=function(im,...args){
    const value=originalDraw.call(this,im,...args);
    if(fixture&&typeof af310AlizeImage!=='undefined'&&im===af310AlizeImage&&args.length===8){
      const m=this.getTransform();
      fixture.draws.push({frame:args[0]/64+args[1]/64*4,w:args[6],h:args[7],x:m.e,y:m.f,flip:m.a<0,alpha:this.globalAlpha});
    }
    return value;
  };
  const card='afn_alize_bicakli';
  function make(id,team,lane,x,uid){
    const s=heroStats(id);
    return {uid,team,lane,x,hp:uid===1?s.hp:10000,maxHp:uid===1?s.hp:10000,
      speed:0,mass:s.mass,power:s.power,atk:s.atk,cd:100000,attackPeriod:s.period,phase:0,
      heroType:id,level:s.level,isHero:false,isRoster:true,spawnedAt:elapsed,showLabelUntil:0,
      facingDir:team==='ally'?1:-1,dots:{},_af285R:uid===1?10:Infinity};
  }
  function stopRaf(){if(af316Raf)cancelAnimationFrame(af316Raf);}
  return {
    begin(){
      window.__AFPOnlineContext=null;
      window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
      try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
      stopRaf();
      if(!playing)throw Error('offline engine did not start');
    },
    ready(){draw(.016);return !!battlefieldCacheCanvas&&!!battlefieldCacheKey&&window.__AFPBattleSceneFrameReady===true;},
    async preload(){
      if(typeof af310AlizeAtlas==='function'){
        af310AlizeAtlas();await af310AlizeImage.decode();
        if(af310AlizeImage.naturalWidth!==256||af310AlizeImage.naturalHeight!==192)throw Error('bad atlas dimensions');
      }
    },
    setup(team,lane){
      stopRaf();playing=true;battlePaused=false;gameMode='arena';gameSpeed=1;elapsed=10;
      enemyClock=0;eventClock=0;window.__AFPOnlineContext=null;window.__afSeed=0x310a11;
      af330State=0x310a11;af285ResetBattleEffects();af323Shots=[];af323Resolved=[];
      shots=[];particles=[];combatTexts=[];fallenUnits=[];
      const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally',x=team==='ally'?.40:.60;
      const actor=make(card,team,lane,x,1);
      const a=make('af37_agir_zirhli',foe,lane,x+dir*.105,2);
      const b=make('af37_kilicli_asker',foe,lane,x+dir*.165,3);
      units=[actor,a,b];fixture={actor,a,b,team,lane,dir,x,damage:[],draws:[],errors:window.__arenaForgeTickErrors||0};
      last=performance.now();lastPresentedFrame=last;
      return {x,atk:actor.atk,targetX:a.x,secondX:b.x,phase:actor._af285S||0};
    },
    step(){
      stopRaf();const g=fixture;g.draws=[];
      enemyClock=0;eventClock=0;
      tick(last+40);stopRaf();
      const u=g.actor,P=af285PoseOf(u);
      const f=af285Fx.find(f=>f.k==='shadow_dash'&&f.card===card&&f.team===g.team);
      return {time:elapsed,x:u.x,phase:P?.s||0,progress:P?.p||0,hp:[u.hp,g.a.hp,g.b.hp],
        event:f?{x0:f.x0,x1:f.x1,t0:f.t0,life:f.life,age:elapsed-f.t0}:null,
        damage:g.damage.slice(),frames:g.draws.slice(),vis:u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null,
        errors:(window.__arenaForgeTickErrors||0)-g.errors};
    },
    hud(){
      return Object.fromEntries(['#game','#hud','#battleRoster','#skill','#skill2','#matchTime','#gold'].map(sel=>{
        const el=document.querySelector(sel);if(!el)return [sel,null];const r=el.getBoundingClientRect(),c=getComputedStyle(el);
        return [sel,{x:r.x,y:r.y,w:r.width,h:r.height,display:c.display,visibility:c.visibility,opacity:c.opacity}];
      }));
    },
    end(){stopRaf();fixture=null;playing=false;}
  };
})();
`;
function prepared(p){
  const s=fs.readFileSync(p,'utf8');assert.equal(s.split(marker).length,2);return s.replace(marker,probe+marker);
}
async function main(){
  const variants={base:prepared(basePath),candidate:prepared(candidatePath)};
  const server=createServer((req,res)=>{
    const v=req.url.split('/')[1];if(!variants[v]){res.writeHead(404);return res.end();}
    res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'});res.end(variants[v]);
  });
  await new Promise(r=>server.listen(0,'127.0.0.1',r));
  let browser;
  const results={};
  try{
    browser=await chromium.launch({args:['--no-sandbox']});
    for(const variant of ['base','candidate']){
      const errors=[],page=await browser.newPage({viewport:{width:740,height:360}});
      page.on('pageerror',e=>errors.push(String(e)));
      page.on('console',m=>{if(/\[AF285\].*(etki|hata)|savaş döngüsü hatası/i.test(m.text()))errors.push(m.text());});
      // QA fixture only. Production entry, tutorial and matchmaking remain untouched.
      await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
      await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
      await page.goto('http://127.0.0.1:'+server.address().port+'/'+variant,{waitUntil:'load',timeout:120000});
      await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310AlizeQA,{},{timeout:90000});
      const guest=page.locator('button[data-act="guest"]').first();
      await guest.waitFor({state:'visible',timeout:45000});await guest.click();await guest.waitFor({state:'hidden',timeout:45000});
      await page.evaluate(()=>window.af310AlizeQA.begin());
      await page.waitForFunction(()=>window.af310AlizeQA.ready(),{},{timeout:60000});
      await page.evaluate(()=>window.af310AlizeQA.preload());
      results[variant]=[];
      for(const [width,lane] of [[740,0],[740,1],[740,2],[800,1]]){
        await page.setViewportSize({width,height:360});
        for(const team of ['ally','enemy']){
          const label=variant+'-'+width+'-'+team+'-'+lane;
          const initial=await page.evaluate(({team,lane})=>window.af310AlizeQA.setup(team,lane),{team,lane});
          const trace=[],captured=new Set();
          const hud=await page.evaluate(()=>window.af310AlizeQA.hud());
          for(let i=0;i<65;i++){
            const row=await page.evaluate(()=>window.af310AlizeQA.step());
            trace.push(row);
            const phase=row.event?(row.event.age<.085?'impact':row.event.age>=.21?'fade':'trail'):row.phase===1&&row.progress>.35?'wind':row.phase===2&&row.progress>.35?'cast':null;
            if((i===0||phase)&&!captured.has(phase||'start')){
              const key=phase||'start';captured.add(key);
              await page.screenshot({path:path.join(out,label+'-'+key+'.png'),timeout:20000});
            }
            if(row.damage.length>=2&&row.time>row.damage[0].t+.43)break;
          }
          const record={label,width,lane,team,initial,hud,trace,frames:trace.flatMap(t=>t.frames.map(f=>f.frame)),captured:[...captured],errors:errors.slice()};
          results[variant].push(record);fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
          console.log(label,JSON.stringify({damage:trace.at(-1).damage,frames:[...new Set(record.frames)],captured:record.captured,errors}));
        }
      }
      await page.evaluate(()=>window.af310AlizeQA.end());await page.close();
    }
    const a=results.base,b=results.candidate;
    assert.equal(a.length,8);assert.equal(b.length,8);
    const metrics=[];
    for(let i=0;i<a.length;i++){
      const old=a[i],now=b[i],last=now.trace.at(-1),oldLast=old.trace.at(-1);
      assert.equal(last.damage.length,2,now.label+' two real damage events required');
      assert.ok(last.damage.every(d=>d.before>d.after&&d.actual>0),now.label+' no damage');
      assert.ok(now.trace.some(t=>t.event&&Math.abs(t.event.x1-t.event.x0)>.05),now.label+' no deliberate travel');
      assert.deepEqual(last.damage,oldLast.damage,now.label+' damage parity');
      assert.deepEqual(now.trace.map(t=>[t.time,t.x,t.hp,t.phase,t.event]),old.trace.map(t=>[t.time,t.x,t.hp,t.phase,t.event]),now.label+' mechanics parity');
      assert.ok(now.frames.some(x=>x>=0&&x<4)&&now.frames.some(x=>x>=4&&x<8)&&now.frames.some(x=>x>=8&&x<12),now.label+' all visual phases must render');
      assert.ok(now.trace.some(t=>t.vis&&t.vis.px>0),now.label+' actual sprite footprint missing');
      assert.ok(now.trace.every(t=>t.errors===0),now.label+' tick errors');
      assert.deepEqual(now.errors,[]);assert.deepEqual(old.errors,[]);
      metrics.push({label:now.label,damage:last.damage,frames:[...new Set(now.frames)],captured:now.captured});
    }
    fs.writeFileSync(path.join(out,'acceptance.json'),JSON.stringify(metrics,null,2));
    console.log('ALIZE_CONTROLLED_BATTLE_GATE_PASS; human visual review still required');
  }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
