const fs=require('node:fs'), http=require('node:http'), crypto=require('node:crypto');
const {chromium}=require('/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const src=fs.readFileSync(process.argv[2]);
const sha=crypto.createHash('sha256').update(src).digest('hex');
const w=+process.argv[3], folder=process.argv[4];
fs.mkdirSync(folder,{recursive:true});
const httpd=http.createServer((req,res)=>req.url==='/'?res.setHeader('Content-Type','text/html; charset=utf-8').end(src):res.writeHead(404).end());
(async()=>{
 await new Promise(r=>httpd.listen(0,'127.0.0.1',r));
 const url='http://127.0.0.1:'+httpd.address().port+'/';
 const b=await chromium.launch({executablePath:'/workspace/shared/km-p0-natural/tools/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']});
 try{
  const p=await b.newPage({viewport:{width:w,height:360}});
  const errors=[];p.on('pageerror',e=>errors.push(String(e)));
  await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await p.route('**/*',r=>r.request().url().startsWith(url)?r.continue():r.abort());
  await p.goto(url,{waitUntil:'load',timeout:90000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.__AFPBossGaitQA);
  const g=p.locator('button[data-act=guest]').first();await g.click();await g.waitFor({state:'hidden'});
  await p.evaluate(()=>{window.__afVsPass=true;try{window.__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false}window.__AFPBossGaitQA.lab.begin();});
  await p.evaluate(()=>__AFPBossGaitQA.ready());
  await p.waitForTimeout(2600);
  const all=await p.evaluate(()=>__AFPBossGaitQA.defs()),keys=process.env.BOSS_KEY?all.filter(x=>x===process.env.BOSS_KEY):all,rows=[];
  for(const k of keys){
   const row=await p.evaluate(key=>{const qa=__AFPBossGaitQA,L=qa.lab;L.clear();
    L.mode(key==='echo.mirror_executioner'?'echo':key==='boss.spider_queen'?'boss':key.startsWith('afp263:')?'duel':'tower');
    const q=L.spawn({key,x:.6,lane:1});L.set(q,{__walk:true});L.step(14,.016667);
    return {ready:qa.ready()[key]??null,pose:L.probe(q),visual:L.unit(q)._vis??null};
   },k);
   const id=k.replaceAll(':','-').replaceAll('.','-');
   const clip={x:Math.round(w*.415),y:38,width:Math.round(w*.37),height:169};
   await p.screenshot({path:folder+'/'+id+'-walk.png',clip});
   const atk=await p.evaluate(()=>{const L=__AFPBossGaitQA.lab;L.set(0,{__walk:false});L.attack(0);L.step(4,.016667);return L.probe(0)});
   await p.screenshot({path:folder+'/'+id+'-attack.png',clip});
   rows.push({key:k,...row,attack:atk});
   fs.writeFileSync(folder+'/RESULT.json',JSON.stringify({sha,width:w,errors,rows},null,2));
   console.log(w,k,row.ready,row.pose?.type,row.visual?.x);
  }
 }finally{await b.close();httpd.close();}
})().catch(e=>{console.error(e);httpd.close();process.exitCode=1;});
