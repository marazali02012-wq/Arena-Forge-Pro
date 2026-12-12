'use strict';
// Diagnostic: live, on-field units that are never drawn in a frame (invisible minion), per type.
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out,ms='30000',seed='7',vw='740',nUnits='36']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe=fs.readFileSync(__dirname+'/probe.js','utf8')+fs.readFileSync(__dirname+'/ablate.js','utf8');
const hook=`window.__visHook=function(){const miss={},seen={},drawn=new Set();let frames=0;
 const dh=drawHero;drawHero=function(u){if(u)drawn.add(u);return dh.apply(this,arguments)};
 const d=draw;draw=function(){drawn.clear();const r=d.apply(this,arguments);if(!playing)return r;frames++;
  for(const u of units){if(!(u.hp>0)||u.isBarrier)continue;const k=(u.heroType||u.enemyType||'?')+(u.isSummon?'#summon':'');seen[k]=(seen[k]||0)+1;
   let hid=false;try{hid=af264Hidden(u)||af264Buried(u)||afp179IsBuried(u)}catch(_){}if(hid)continue;
   if(u.x<-.02||u.x>1.02)continue;if(!drawn.has(u)){const m=miss[k]||(miss[k]={n:0,ex:null});m.n++;if(!m.ex)m.ex={x:+u.x.toFixed(3),lane:u.lane,team:u.team,hp:Math.round(u.hp),el:+elapsed.toFixed(2),flags:Object.keys(u).filter(q=>/hid|stealth|invis|bur|captive|alpha|vis/i.test(q)).map(q=>q+'='+String(u[q]).slice(0,20))};}}
  return r;};
 window.__visOut=()=>({frames,miss,seen});};\n`;
(async()=>{
 const src=fs.readFileSync(file,'utf8');if(src.split(marker).length!==2)throw Error('marker');
 const served=src.replace(marker,probe+hook+marker);
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(served);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{
  const p=await b.newPage({viewport:{width:+vw,height:360}}),err=[];p.on('pageerror',e=>err.push(String(e).slice(0,300)));
  await p.addInitScript(([nat,ro])=>{window.__afNatural=nat;if(ro)window.__afRoster=ro.split(',');window.__afHpMul=3;localStorage.setItem('afpFtueOffV1','1');localStorage.setItem('arenaForgeProSettingsV274',JSON.stringify({lowGraphics:false,sound:false,music:false}));},[!!process.env.NAT,process.env.ROSTER||'']);
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.afStall&&window.__visHook,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.waitFor({state:'visible'});await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(()=>window.__visHook());
  const r=await p.evaluate(([n,ms,seed])=>afStall.run(n,ms,seed),[+nUnits,+ms,+seed]);
  const v=await p.evaluate(()=>window.__visOut());
  fs.writeFileSync(out,JSON.stringify({err,v,summary:{elapsed:r.summary.elapsed,errors:r.summary.errors,live:r.summary.live}},null,1));
  const bad=Object.entries(v.miss).map(([k,m])=>[k,m.n,v.seen[k],+(m.n/v.seen[k]).toFixed(3),m.ex]).sort((a,b)=>b[3]-a[3]);
  console.log(JSON.stringify({frames:v.frames,err:err.slice(0,3),bad:bad.slice(0,15)}));
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
