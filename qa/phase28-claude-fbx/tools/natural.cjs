'use strict';
// Real game loop (no manual tick/draw): spawn units and sample the atlas audit key while they move.
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,typesArg,gl='1']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
(async()=>{let s=fs.readFileSync(file,'utf8').replace(marker,`window.__natLab={spawn(types){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;try{startGame('arena');}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false;}
 units.length=0;let i=0;for(const t of types){const st=heroStats(t);const u={uid:7000+i,team:'ally',lane:i%3,x:.1,hp:st.hp*80,maxHp:st.hp*80,atk:0,power:st.power,speed:st.speed,mass:st.mass,cd:9,attackPeriod:st.period,phase:0,heroType:t,level:st.level,isRoster:true,isHero:false,facingDir:1,dots:{},spawnedAt:elapsed};units.push(u);try{af264Start(u)}catch(_){};i++;}
 for(const n of ['06','07','13','14','15'])window['__A'+n+'Audit']=new WeakMap();window.__natU=units.slice();},
 sample(){return window.__natU.map(u=>{let a=null;for(const n of ['06','07','13','14','15']){const q=window['__A'+n+'Audit'].get(u);if(q)a=q;}return [u.heroType,+u.x.toFixed(4),a?a.key:null];});},mode(){return af321Mode}};\n`+marker);
 if(gl==='1')s=s.replace('const software=/swiftshader|','const software=/__qa_never__|');
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(s);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:gl==='1'?['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']:['--no-sandbox','--disable-gpu','--disable-webgl']});
 try{const p=await b.newPage({viewport:{width:800,height:360}});await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.__natLab,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(ts=>__natLab.spawn(ts),typesArg.split(','));
  const cnt={};let prev=null;
  for(let k=0;k<40;k++){await p.waitForTimeout(120);const sm=await p.evaluate(()=>__natLab.sample());
   for(const [t,x,key] of sm){const c=cnt[t]||(cnt[t]={walk:0,idle:0,other:0,moved:0});const px=prev&&prev.find(q=>q[0]===t);if(px&&x!==px[1]){c.moved++;if(key==='walk')c.walk++;else if(key==='idle')c.idle++;else c.other++;}}prev=sm;}
  console.log(JSON.stringify({mode:await p.evaluate(()=>__natLab.mode()),cnt}));
 }finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exitCode=1});
