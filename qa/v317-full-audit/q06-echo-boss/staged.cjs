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
  await p.addInitScript(()=>{const method=CanvasRenderingContext2D.prototype.fillText;window.echoWords=[];
   CanvasRenderingContext2D.prototype.fillText=function(word,...args){
    if(window.echoAuditWords)window.echoWords.push(String(word));
    return method.call(this,word,...args);
   };
  });
  await p.route('**/*',r=>r.request().url().startsWith(url)?r.continue():r.abort());
  await p.goto(url,{waitUntil:'load',timeout:90000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.__AFPBossGaitQA);
  const g=p.locator('button[data-act=guest]').first();await g.click();await g.waitFor({state:'hidden'});
  await p.evaluate(()=>{window.__afVsPass=true;try{window.__AFP171Bridge.startGame('tower');}finally{window.__afVsPass=false}window.__AFPBossGaitQA.lab.begin();});
  await p.evaluate(()=>__AFPBossGaitQA.ready());
  await p.waitForTimeout(2600);
  const data=await p.evaluate(()=>{const L=__AFPBossGaitQA.lab;L.clear();L.mode('echo');
   const i=L.spawn({key:'echo.mirror_executioner',heroType:'af37_kizil_sovalye',x:.65,lane:1,speed:0});
   L.set(i,{showLabelUntil:999});window.echoWords.length=0;window.echoAuditWords=true;
   const j=L.dummy({team:'enemy',lane:0,x:.55});
   L.set(j,{heroType:'af37_kizil_sovalye',facingDir:-1});
   const k=L.dummy({team:'ally',lane:2,x:.52});L.set(k,{heroType:'af37_agir_zirhli'});
   L.step(65,.016667);return [i,j,k].map(n=>({x:L.unit(n).x,px:L.unit(n)._vis?.px,ground:L.probe(n)?.ground,atk:L.unit(n).atk,hp:L.unit(n).hp}));});
  await p.screenshot({path:folder+'/match.png'});
  fs.writeFileSync(folder+'/RESULT.json',JSON.stringify({sha,width:w,errors,data,words:await p.evaluate(()=>[...new Set(window.echoWords)])},null,2));
  console.log(data);
 }finally{await b.close();httpd.close();}
})().catch(e=>{console.error(e);httpd.close();process.exitCode=1;});
