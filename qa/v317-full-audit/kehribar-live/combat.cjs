const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [input,out]=process.argv.slice(2), raw=fs.readFileSync(input,'utf8').replace(/\r\n/g,'\n');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
assert.equal(raw.split(marker).length,2);
const fixture=`
window.qaBodyPreview=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);};
 let subject=null,enemy=null;
 
 function make(type,team,lane,x,uid){const s=heroStats(type);return {uid,team,lane,x,hp:10000,maxHp:10000,
 speed:0,mass:s.mass,power:s.power,atk:0,cd:100000,attackPeriod:s.period||1,phase:0,heroType:type,level:s.level,isHero:false,
 isRoster:true,spawnedAt:elapsed,showLabelUntil:0,facingDir:team==='ally'?1:-1,dots:{},_af285R:Infinity};}
 return {begin(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
 try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}stop();if(!playing)throw Error('No engine');},
 ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
 subjectStart(team,lane){
  stop(); elapsed=10;last=performance.now();lastPresentedFrame=last; enemyClock=0;eventClock=0;
  af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
  window.__AF321_FORCE_2D=true;af321Mode='2d';
  af330State=0x316;let seed=0x316; Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  const dir=team==='ally'?1:-1;
  subject=make('afn_kehribar_sovalye',team,lane,.5-dir*.23,701);
  subject.atk=100;subject.cd=.20;subject.speed=dir*Math.abs(Number(heroStats(subject.heroType).speed)||.055);
  delete subject._af285R;
  enemy=make('af37_agir_zirhli',team==='ally'?'enemy':'ally',lane,.50,702);
  enemy.cd=.9;enemy.atk=70;enemy.speed=-dir*.025;
  units=[subject,enemy];draw(0);
 },
 status(){const S=subject._af321,V=S?.V,K=S?.K,M=S?.M,r=subject._vis;
   const feet=K&&M&&V?['L','R'].map((side,i)=>{const pt=K.rig['f'+side],f=AF321.apply(M,AF321.BONES.SH[i]*6,pt[0],pt[1]);return [V[0]*f[0]+V[2]*f[1]+V[4],V[1]*f[0]+V[3]*f[1]+V[5]];}):null;
   return {atlas:subject.__qaAtlas||null,phase:subject._af285S||0,enemyStun:enemy.stunUntil||0, effects:af285Fx.filter(f=>f.card==='afn_kehribar_sovalye').map(f=>[f.k,f.x0,f.lane,f.team,f.a,f.b]),quake:afV310QuakeQueue.map(f=>[f.lane,f.team,f.wave]),t:elapsed,kind:K?.name,fit:K?.mesh?.nv,hp:subject.hp,enemyHp:enemy.hp,x:subject.x,enemyX:enemy.x,facing:subject.facingDir,hits:subject._afHits||0,hurt:S?.hurt||0,walk:S?.wW||0,tau:S?.tau??null,feet,vis:r?{x:r.x,y:r.y,top:r.top,px:r.px}:null,err:window.__afLastDrawError||null};
 },
 warm(){draw(0);return this.status();},
 step(){stop();enemyClock=0;eventClock=0;enemyEnergy=0;enemyGoldClock=0;tick(last+40);stop();return this.status();},
 stop(){stop();playing=false;}
 };
})();
`;
const probe="   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir);";
assert.equal(raw.split(probe).length,2);
const doc=raw.replace(marker,fixture+marker).replace(probe,"   u.__qaAtlas={state,frame,special:!!useSpecial};\n"+probe);
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 const server=createServer((_,res)=>{res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(doc);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try{
  browser=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage']});
  const page=await browser.newPage({viewport:{width:740,height:360}}),errors=[];
  page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.qaBodyPreview,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  await page.evaluate(()=>qaBodyPreview.begin());await page.waitForFunction(()=>qaBodyPreview.ready(),{},{timeout:60000});
  const rows=[];
  for(const [width,team,lane] of [[740,'ally',1],[800,'enemy',1]]){
    await page.setViewportSize({width,height:360});
    await page.evaluate(([t,l])=>qaBodyPreview.subjectStart(t,l),[team,lane]);
    await page.waitForFunction(()=>{const v=qaBodyPreview.warm();return !!(v.atlas&&v.vis);},{},{timeout:22000});
    const trace=[],seen=new Set();
    for(let i=0;i<125;i++){
      const p=await page.evaluate(()=>qaBodyPreview.step());trace.push(p);
      if(p.atlas&&p.vis){
        const key=p.atlas.state+'-'+p.atlas.frame;
        if(!seen.has(key)){seen.add(key);await page.screenshot({path:out+'/'+team+'-'+key+'.png'});}
      }
    }
    const summary={walk:[...seen].filter(x=>x.startsWith('walk-')),attack:[...seen].filter(x=>x.startsWith('attack-')),maxHits:Math.max(...trace.map(p=>p.hits)),minEnemyHp:Math.min(...trace.map(p=>p.enemyHp)),minHp:Math.min(...trace.map(p=>p.hp))};
    rows.push({width,team,lane,summary,trace});
    fs.writeFileSync(out+'/results.json',JSON.stringify({rows,errors},null,2));
    console.log(team,JSON.stringify(summary));
    assert(trace.every(p=>!p.err&&p.vis),'draw failure');
    assert(summary.walk.length>=2,'missing walking poses');
    assert(summary.attack.length>=2,'missing attack poses');
    assert(summary.maxHits>0&&summary.minEnemyHp<10000,'no real damage');
  }
  assert.deepEqual(errors,[]);
 }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
