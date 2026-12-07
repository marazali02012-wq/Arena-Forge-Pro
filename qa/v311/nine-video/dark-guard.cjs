const fs=require('fs'),http=require('http'),assert=require('assert'),{chromium}=require('playwright');
const file=process.argv[2]||'/tmp/arena-fix/build/app/src/main/assets/www/index.html';
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const source=fs.readFileSync(file,'utf8');
const probe=`
window.bossAudit = (mode)=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf);af316Raf=0;};
 window.__AF321_FORCE_2D=true;window.__AFPOnlineContext=null;
 window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;window.__afSeed=311;
 af35ForcedDiff='hard';af35ForcedKind=mode;
 try{startGame('duel');}finally{window.__AFPQueueFallbackBypass=false;window.__afVsPass=false;}
 stop();
 if(!playing)throw new Error('Duel did not start');
 const a=()=>({hp:enemySharedHP,count:units.filter(u=>u.team==='enemy'&&u.isBoss&&u.hp>0).length,
  pending:af36BossPending(),guard:af285GuardianPending()});
 if(mode==='online'){af35MatchKind='dark';window.__AFPOnlineContext={active:true,localBot:false};}
 const before=a();enemySharedHP=0;enemyLaneHP.fill(0);af285PrepareModeResult();
 const after=a();const second=af36ForceBoss();
 const live=units.find(u=>u.team==='enemy'&&u.isBoss&&u.hp>0);
 if(live)live.hp=0;
 enemySharedHP=0;enemyLaneHP.fill(0);af285PrepareModeResult();
 const dead=a();playing=false;window.__AFPOnlineContext=null;
 return {mode,before,after,second,dead};
};
`;
const modified=source.replace(marker,probe+marker);
(async()=>{
  assert.notEqual(source,modified);
  const server=http.createServer((req,res)=>{res.setHeader('content-Type','text/html; charset=utf-8');res.end(modified);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
  let browser;
  try{
   browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-webgl','--disable-gpu']});
   const p=await browser.newPage({viewport:{width:740,height:360}});
   const errors=[];p.on('pageerror',e=>errors.push(String(e)));
   p.on('console',m=>{if(m.type()==='error'&&/tick|boss|raid/i.test(m.text()))console.log('ERR',m.text())});
   await p.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
   await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
   const uri='http://127.0.0.1:'+server.address().port+'/';
   await p.goto(uri,{waitUntil:'load',timeout:90000});
   await p.waitForFunction(()=>window.afp309BootReady&&window.bossAudit,{},{timeout:60000});
   const g=p.locator('button[data-act="guest"]').first();await g.click();await g.waitFor({state:'hidden'});
   for(const m of ['dark','secret','online']){
    const d=await p.evaluate(x=>bossAudit(x),m);console.log(JSON.stringify(d));
    if(process.env.EXPECT_FIX==='1'&&m==='dark'){
      assert.equal(d.after.hp,1);assert.equal(d.after.count,1);assert.equal(d.second,false);assert.equal(d.dead.hp,0);assert.equal(d.dead.guard,false);
    }else{assert.equal(d.after.hp,0);assert.equal(d.after.count,0);}
   }
   console.log('pageErrors',errors);
  }finally{await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
