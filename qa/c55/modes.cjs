// Shared engine entry smoke only. No UI gates, timers, progression or settlements.
const fs=require('fs'),{chromium}=require('playwright'),http=require('http');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const raw=fs.readFileSync(process.argv[2],'utf8');
if(raw.split(marker).length!==2)throw Error('engine anchor');
const src=Buffer.from(raw.replace(marker,`
window.probeEntry=()=>{
 window.__afVsPass=true;window.__AFPQueueFallbackBypass=true;window.__afSeed=326;
 const rows=[];
 for(const id of ['flag','colossus','tower','campaign','sky','dark','secret','echo']){
  const mode=id==='colossus'?'boss':['dark','secret'].includes(id)?'duel':id;
  window.__AFPColossusPvEContext.active=id==='colossus';
  if(mode==='duel'){af35ForcedKind=id;af35ForcedDiff=id==='dark'?'hard':'normal'}
  window.__AFPBattleSceneFrameReady=false;
  if(af36IsCustom(mode))af36Start(mode);else startGame(mode);
  const ok=playing&&gameMode===mode&&window.__AFPBattleSceneFrameReady&&battleHandSlots.length===5&&
   (mode!=='duel'||af35MatchKind===id)&&!window.__afDrawErrors;
  rows.push([id,gameMode,!!ok]);
  cancelAnimationFrame(af316Raf);playing=false;af36Run.mode=null;
 }
 return rows;
};
`+marker));
const server=http.createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(src)});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--disable-gpu','--proxy-server=127.0.0.1:9']});
 try{
  const p=await b.newPage({viewport:{width:800,height:360}});
  await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await p.goto('http://127.0.0.1:'+server.address().port,{timeout:90000});
  await p.waitForFunction(()=>window.afp309BootReady);
  const rows=await p.evaluate(()=>probeEntry());console.log(rows);
  if(!rows.every(r=>r[2]))throw Error('first draw');
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>server.close());
