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
      const s=heroStats(id),tank=heroStats('af37_agir_zirhli'),squad=[],packs=[],targets=[];
      for(let l=0;l<3;l++){
        for(let n=0;n<2;n++){
          const pos=team==='ally'?.34+n*.075:.66-n*.075;
          const xs=af214SquadPlacement(id,l,pos,team);
          if(!xs||xs.length!==2)throw Error('real group placement failed');
          const pair=af214SpawnSquad(id,team,l,xs,s,s.level);
          packs.push(pair);squad.push(...pair);
        }
        const x=team==='ally'?.76:.24;
        const target={uid:900+l,team:foe,lane:l,x,hp:10000,maxHp:10000,speed:0,atk:tank.atk,mass:tank.mass,power:tank.power,cd:1e6,attackPeriod:tank.period,phase:0,heroType:'af37_agir_zirhli',level:tank.level,isRoster:true,isHero:false,dots:{},_af285R:Infinity};
        units.push(target);targets.push(target);
      }
      for(const pair of packs){pair[0]._af285R=10;pair[1]._af285R=Infinity;}
      g={squad,packs,targets,hits:[],events:[],goldStrokes:0,shotRefs:new WeakSet(),launches:[],errors:window.__arenaForgeTickErrors||0};
      last=performance.now();lastPresentedFrame=last;draw(.016);
      return {packs:packs.map(pair=>pair.map(u=>({x:u.x,hp:u.hp,side:u._afSkeletonCloneSide,lane:u.lane}))),distinct:new Set(packs.map(p=>p[0]._af290Group)).size,same:packs.every(p=>p[0]._af290Group===p[1]._af290Group)};

    },
    step(){
      stop();enemyClock=0;eventClock=0;tick(last+40);stop();
      for(const f of af285Fx.filter(f=>f.card===id&&f.k==='scout_arrow'))if(!g.events.some(e=>e.id===f.id))g.events.push({id:f.id,t:f.t0,life:f.life,x:f.x0});
      const state=u=>({x:u.x,hp:u.hp,cd:u.cd,phase:u._af285S||0,slow:u.slowUntil||0,alive:units.includes(u)});
      return {t:elapsed,units:g.squad.map(state),targets:g.targets.map(state),hits:g.hits.slice(),events:g.events.map(e=>({t:e.t,life:e.life,x:e.x})),vis:g.squad.map(u=>u._vis?{x:u._vis.x,y:u._vis.y,px:u._vis.px}:null),targetVis:g.targets.map(u=>u._vis?.x??null),errors:(window.__arenaForgeTickErrors||0)-g.errors};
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
   for(const width of [740,800]){
    await page.setViewportSize({width,height:360});
    for(const team of ['ally','enemy']){
     const label=variant+'-'+width+'-'+team;
     const init=await page.evaluate(team=>window.af310ArcherQA.setup(team,1),team);
     assert.equal(init.distinct,6);assert.ok(init.same);
     const trace=[];
     for(let i=0;i<130;i++){
      trace.push(await page.evaluate(()=>window.af310ArcherQA.step()));
      if([0,24,48,72,96,129].includes(i))await page.screenshot({path:path.join(out,label+'-'+i+'.png')});
     }
     results[variant].push({label,init,trace,errors:errors.slice()});
     fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(results,null,2));
    }
   }
   await page.evaluate(()=>window.af310ArcherQA.end());await page.close();
  }
  const mech=r=>({t:r.t,units:r.units,targets:r.targets,hits:r.hits,events:r.events,errors:r.errors});
  assert.equal(results.original.length,4);assert.equal(results.candidate.length,4);
  for(let j=0;j<4;j++){
   const a=results.original[j],b=results.candidate[j];assert.deepEqual(a.init,b.init);
   assert.deepEqual(a.trace.map(mech),b.trace.map(mech));assert.deepEqual(a.errors,[]);assert.deepEqual(b.errors,[]);
   let shifted=0,max=0;
   for(let i=0;i<b.trace.length;i++){
    const x=a.trace[i],y=b.trace[i];assert.equal(y.errors,0);
    for(let g=0;g<6;g++){
     const pair=b.init.packs[g],f=g*2+pair.findIndex(p=>p.side===-1),r=g*2+pair.findIndex(p=>p.side===1);
     assert.ok(x.vis[f]&&y.vis[f]&&x.vis[r]&&y.vis[r]);
     assert.ok(Math.abs(y.vis[f].x-x.vis[f].x)<.01,'front shift');
     const dx=y.vis[r].x-x.vis[r].x;
     assert.ok(Math.abs(dx)<=y.vis[r].px*.5+.01,'rear shift exceeds cap');
     if(Math.abs(dx)>10)shifted++;
     max=Math.max(max,Math.abs(dx));
    }
    assert.deepEqual(x.targetVis,y.targetVis);
   }
   assert.ok(shifted>0,b.label+' no crowded shift');
   assert.ok(b.trace.at(-1).hits.some(h=>h.kind==='basic'&&h.after<h.before));
   assert.ok(b.trace.at(-1).hits.some(h=>h.kind==='skill'&&h.after<h.before));
   console.log('M03_DENSE',b.label,JSON.stringify({groups:6,archers:12,targets:3,shifted,max,hits:b.trace.at(-1).hits.length}));
  }
  console.log('M03_DENSE_PARITY_PASS');
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);fs.writeFileSync(path.join(out,'failure.txt'),String(e.stack||e));process.exitCode=1;});
