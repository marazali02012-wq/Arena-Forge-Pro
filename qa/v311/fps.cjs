'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),http=require('node:http'),crypto=require('node:crypto');
const {chromium}=require('playwright');
const p={'310':'v310-package.html','311':'build/app/src/main/assets/www/index.html'};
const wanted={'310':'2bbfed09642e5a62271b62f50a27698de9534a6eef1d9696730562fb2a5d5151','311':'0b60e2b63dbcc4a20df49a461c2c8c3936ce7c026856249c8e6d0aae94b68adf'};
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=`
window.afpFpsQA=(()=>{
 let run=null, damage=0;
 const rawHit=af323ApplyHit,rawDraw=draw;
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=0;};
 af323ApplyHit=function(u,v,...rest){const hp=v.hp;const r=rawHit.call(this,u,v,...rest);if(v.hp<hp)damage++;return r;};
 draw=function(dt){const t=performance.now(),res=rawDraw(dt);if(run&&t>=run.begin&&t<run.end&&dt>0)run.frames.push([t,performance.now()-t,units.length,!!af222W.cap,DPR]);return res;};
 return {
  start(){
    window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;
    try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
    stop();if(!playing)throw Error('no engine');
  },
  ready(){draw(0);return !!battlefieldCacheCanvas&&window.__AFPBattleSceneFrameReady&&AFX.stats().loaded>=7;},
  async measure(ms){
    stop();playing=true;battlePaused=false;elapsed=10;window.__afSeed=0x311fa;af330State=0x311fa;
    enemyClock=-100;eventClock=-100;af285ResetBattleEffects();AFX.clear();units=[];fallenUnits=[];shots=[];particles=[];combatTexts=[];af323Shots=[];af323Resolved=[];
    const id='af37_kilicli_asker',stats=heroStats(id);
    for(const team of ['ally','enemy'])for(let lane=0;lane<3;lane++)for(let pack=0;pack<3;pack++){
      const d=team==='ally'?-1:1,x=.5+d*(.033+pack*.061);
      for(const [i,u] of af214SpawnSquad(id,team,lane,[x,x+d*.020],stats,stats.level).entries()){
        u.hp=u.maxHp=5000;u.cd=.12+(pack+i)*.05;u._af285R=Infinity;
      }
    }
    const n=units.length,err0=window.__arenaForgeTickErrors||0;
    last=performance.now();lastPresentedFrame=last;af316Raf=requestAnimationFrame(tick);
    await new Promise(r=>setTimeout(r,2300));
    const start=performance.now(), hits0=damage;
    run={begin:start,end:start+ms,frames:[]};
    await new Promise(r=>setTimeout(r,ms+25));
    const f=run.frames;run=null;stop();
    const gpu=(()=>{const g=document.createElement('canvas').getContext('webgl');const d=g&&g.getExtension('WEBGL_debug_renderer_info');return d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):null;})();
    return {f,ms,n,hits:damage-hits0,errors:(window.__arenaForgeTickErrors||0)-err0,lastError:window.__arenaForgeLastTickError||null,low:LOW_POWER_DEVICE,backend:af321Mode,w:W,h:H,gpu,playing,paused:battlePaused};
  }
 };
})();
`;
const html={};
for(const v of Object.keys(p)){
 const b=fs.readFileSync(p[v]);assert.equal(crypto.createHash('sha256').update(b).digest('hex'),wanted[v]);
 const s=b.toString('utf8');assert.equal(s.split(marker).length,2);html[v]=s.replace(marker,probe+marker);
}
async function main(){
 const server=http.createServer((req,res)=>{const doc=html[req.url.split('/')[1]];if(!doc){res.writeHead(404).end();return;}res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(doc);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const out=[];
 let browser;
 try{
  browser=await chromium.launch({executablePath:'/tmp/chromium',args:['--no-sandbox','--disable-gpu']});
  const plan=[['310',false],['311',false],['311',true],['310',true],['311',false],['310',false],['310',true],['311',true]];
  for(const [version,low] of plan){
   const ctx=await browser.newContext({viewport:{width:740,height:360},deviceScaleFactor:1});
   const page=await ctx.newPage();const errors=[];
   page.on('pageerror',e=>errors.push(String(e)));
   await page.addInitScript(isLow=>{localStorage.setItem('afpFtueOffV1','1');localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:isLow}));Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8});},low);
   await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
   await page.goto('http://127.0.0.1:'+server.address().port+'/'+version,{waitUntil:'load',timeout:90000});
   await page.waitForFunction(()=>window.afp309BootReady===true&&window.afpFpsQA);
   const guest=page.locator('button[data-act="guest"]').first();await guest.click();await guest.waitFor({state:'hidden'});
   await page.evaluate(()=>afpFpsQA.start());await page.waitForFunction(()=>afpFpsQA.ready(),{},{timeout:45000});
   const v=await page.evaluate(()=>afpFpsQA.measure(7000));v.version=version;v.browser=browser.version();v.pageErrors=errors;
   const q=(a,p)=>[...a].sort((a,b)=>a-b)[Math.ceil(a.length*p)-1];
   v.fps=v.f.length*1000/v.ms;const gap=v.f.slice(1).map((s,i)=>s[0]-v.f[i][0]);
   v.p95Gap=q(gap,.95);v.drawP95=q(v.f.map(s=>s[1]),.95);v.gapOver50=gap.filter(x=>x>=50).length;v.gapOver100=gap.filter(x=>x>=100).length;v.maxGap=Math.max(...gap);v.minUnits=Math.min(...v.f.map(s=>s[2]));v.capFrames=v.f.filter(s=>s[3]).length;
   console.log(JSON.stringify({...v,f:undefined}));out.push(v);fs.writeFileSync('fps-results.json',JSON.stringify(out));
   assert.equal(v.errors,0,v.lastError);assert.equal(errors.length,0);assert.equal(v.low,low);assert.ok(v.f.length>=8&&v.hits>=15&&v.minUnits>=30&&v.playing&&!v.paused);
   if(out.length===2)await page.screenshot({path:'fps-battle.png'});
   await ctx.close();
  }
 }finally{await browser?.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
