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
  const cards=JSON.parse(fs.readFileSync(__dirname+'/cards.json'));
  const all=[];
  for(let i=0;i<cards.length;i+=6){
   const group=cards.slice(i,i+6);
   await p.evaluate(group=>{
    const L=__AFPBossGaitQA.lab;L.clear();L.mode('tower');
    group.forEach(([m,key],j)=>{
     const team=j<3?'ally':'enemy',u=L.dummy({team,lane:j<3?0:2,x:[.27,.5,.73][j%3]});
     L.set(u,{heroType:key,showLabelUntil:0,phase:0,hp:100,maxHp:100,facingDir:j<3?1:-1});
    });
    L.step(6,.016667);
   },group);
   await p.waitForTimeout(400);
   const row=await p.evaluate(group=>{
    const L=__AFPBossGaitQA.lab;L.step(1,2.5);L.step(4,.016667);
    return group.map(([m,key],j)=>{const u=L.unit(j),v=u._vis;
     return {m,key,visible:!!v,x:v?.x,y:v?.y,px:v?.px,top:v?.top,kind:L.probe(j)?.type};
    });
   },group);
   await p.screenshot({path:folder+'/group-'+i/6+'.png'});
   all.push(...row);
   fs.writeFileSync(folder+'/RESULT.json',JSON.stringify({sha,width:w,errors,rows:all},null,2));
   console.log(w,i/6,row.map(o=>[o.m,o.visible,Math.round(o.px||0)]));
  }
 }finally{await b.close();httpd.close();}
})().catch(e=>{console.error(e);httpd.close();process.exitCode=1;});
