// Shared engine entry smoke only. No UI gates, timers, progression or settlements.
const fs=require('fs'),{chromium}=require('playwright'),http=require('http');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const raw=fs.readFileSync(process.argv[2],'utf8');
if(raw.split(marker).length!==2)throw Error('engine anchor');
const src=Buffer.from(raw.replace(marker,`
window.probeEntry=()=>{
 window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;window.__afSeed=326;
 playing=false;af36Run.mode=null;const rows=[];
 for(const id of ['arena','flag','colossus','tower','campaign','sky','dark','secret','echo']){
  const mode=id==='colossus'?'boss':['dark','secret'].includes(id)?'duel':id;
  window.__AFPColossusPvEContext.active=id==='colossus';
  if(mode==='duel'){af35ForcedKind=id;af35ForcedDiff=id==='dark'?'hard':'normal'}
  window.__AFPBattleSceneFrameReady=false;
  if(af36IsCustom(mode))af36Start(mode);else startGame(mode);
  const ok=playing&&gameMode===mode&&window.__AFPBattleSceneFrameReady&&battleHandSlots.length===5&&
   (mode!=='duel'||af35MatchKind===id)&&!window.__afDrawErrors;
  rows.push([id,gameMode,!!ok,fxRun(1,["mage"],mode).pic]);
  cancelAnimationFrame(af316Raf);playing=false;af36Run.mode=null;
 }
 return rows;
};
`+fs.readFileSync(__dirname+"/probe.js","utf8")+marker));
const server=http.createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(src)});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:[...(process.env.GL?['--use-angle=swiftshader','--enable-unsafe-swiftshader']:['--disable-gpu']),'--proxy-server=127.0.0.1:9']});
 try{
  const p=await b.newPage({viewport:{width:800,height:360}});
  await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await p.goto('http://127.0.0.1:'+server.address().port,{timeout:90000});
  await p.waitForFunction(()=>window.afp309BootReady);
  p.on('pageerror',e=>console.error(e.message));
  p.on('console',m=>{if(m.text().includes('[AF285]'))console.log(m.text().slice(0,160))});
  await p.locator('button[data-act=guest]').first().click({timeout:5000});
  const dir=process.argv[3];fs.mkdirSync(dir,{recursive:true});
  await p.waitForTimeout(900);
  for(const width of [740,800]){
   await p.setViewportSize({width,height:360});
   const sets=await p.evaluate(()=>fxInit()); console.log(width,sets.map(x=>x.length));
   if(process.env.GL){
    sets[1]=sets[1].filter(id=>['afn_el_arabali_topcu','af37_savas_muhendisi','mage','af37_orman_okcu'].includes(id));
    sets.pop();
    console.log('WebGL',await p.evaluate(()=>!!document.createElement('canvas').getContext('webgl')));
   }
   for(const [k,ids] of sets.entries()){
    for(let i=0;i<ids.length;i+=10){
     const group=ids.slice(i,i+10);
     await p.evaluate(a=>a.forEach(id=>window.AFNewMinions?.has(id)&&window.AFNewMinions.preload(id,true)),group);
     await p.waitForTimeout(390);
     const {rows,pic}=await p.evaluate(a=>fxRun(...a),[k,group]);
     console.log(JSON.stringify(rows));
     fs.writeFileSync(dir+'/'+width+'-'+k+'-'+i+'.jpg',Buffer.from(pic.split(',')[1],'base64'));
    }
   }
   if(process.env.GL)continue;
   const modes=await p.evaluate(()=>probeEntry());
   for(const row of modes)fs.writeFileSync(dir+'/'+width+'-m-'+row[0]+'.jpg',Buffer.from(row.pop().split(',')[1],'base64'));
   console.log(JSON.stringify(modes));
  }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>server.close());
