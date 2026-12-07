const fs=require('fs'),http=require('http'),{chromium}=require('playwright');
const srv=http.createServer((req,res)=>{res.writeHead(req.url==='/'?200:404,{'Content-Type':'text/html'});req.url==='/'?fs.createReadStream('index.html').pipe(res):res.end();});
(async()=>{await new Promise(r=>srv.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+srv.address().port+'/';const b=await chromium.launch({executablePath:process.cwd()+'/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
try{for(const ftue of ['stock','off']){
 const page=await b.newPage({viewport:{width:740,height:360},isMobile:true,hasTouch:true,deviceScaleFactor:1.5,userAgent:'Mozilla/5.0 (Linux; Android 11; RMX3710 Build/RP1A.200720.011; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/112.0.5615.136 Mobile Safari/537.36'});
 await page.route('**/*',r=>r.request().url().startsWith(url)?r.continue():r.abort());
 if(ftue==='off')await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto(url,{waitUntil:'domcontentloaded',timeout:120000});
 const guest=page.locator('#afqEntry').locator('[data-act=guest]');
 await guest.waitFor({timeout:30000});await guest.click({timeout:10000});
 await page.locator('#afqEntry').waitFor({state:'detached',timeout:20000});
 const sample=()=>page.evaluate(()=>{const w=document.getElementById('afwmWorldScreen'),m=document.getElementById('af207Mount'),f=m?.shadowRoot?.querySelector('.frame'),e=document.elementFromPoint(innerWidth/2,innerHeight/2),c=w&&getComputedStyle(w);return {bridge:!!window.AFPHomeV207,entry:!!document.getElementById('afqEntry'),ready:m?.dataset.ready??null,hidden:w?.hidden??null,display:c?.display??null,opacity:c?.opacity??null,visibility:c?.visibility??null,width:w?.getBoundingClientRect().width??null,shadowWidth:f?.getBoundingClientRect().width??null,center:e?.id||e?.tagName||null,screen:document.documentElement.className};});
 const immediate=await sample();await page.waitForTimeout(3800);const after=await sample();await page.screenshot({path:ftue+'.png',timeout:20000});console.log(JSON.stringify({ftue,immediate,after,errors}));await page.close();
}}finally{await b.close();srv.close();}})().catch(e=>{console.error(e);process.exit(1)});
