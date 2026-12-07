const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const files=process.argv.slice(2);
(async()=>{
const server=createServer((req,res)=>{const i=+new URL(req.url,'http://local').searchParams.get('i');res.setHeader('Content-Type','text/html');fs.createReadStream(files[i]).pipe(res);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
const browser=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
try{
 const res=[];
 for (let i=0;i<files.length;i++){
 const p=await browser.newPage({viewport:{width:740,height:360}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+server.address().port+'/?i='+i,{waitUntil:'domcontentloaded',timeout:90000});
 await p.waitForFunction(()=>window.AFNewMinions&&window.afp309BootReady,null,{timeout:90000});
 const rows=await p.evaluate(async()=>{
 const api=window.AFNewMinions,t='afn_alize_bicakli';
 api.preload(t,true);
 for(let retry=0;api.loaded()<6&&retry<120;retry++)await new Promise(r=>setTimeout(r,50));
 if(api.loaded()<6||api.failed())throw Error('atlas preload');
 const c=document.createElement('canvas');c.width=740;c.height=360;c.id='audit';
 c.style.cssText='position:fixed;inset:0;z-index:2147483647';document.body.appendChild(c);
 const ctx=c.getContext('2d');ctx.fillStyle='#252f40';ctx.fillRect(0,0,740,360);
 let y=62;const rows=[];
 for(const team of ['ally','enemy'])for(const kind of ['forward','turn','knockback']){
  const dir=team==='ally'?1:-1;
  const u={heroType:t,team,x:.5,lane:1,hp:100,phase:0,_afCrowdWantsMove:kind!=='knockback',facingDir:kind==='forward'?dir:-dir};
  ctx.fillStyle='#fff';ctx.font='14px sans-serif';ctx.fillText(team+' '+kind,12,y-18);
  api.draw(u,ctx,10,172,y,47);
  const steps=[];
  for(let j=1;j<=8;j++){u.x+=u.facingDir*.013;const s=api.draw(u,ctx,10+j*.05,172+j*65,y,49);steps.push([s.state,s.frame]);}
  rows.push({team,kind,steps});y+=58;
 }
 return rows;
 });
 await p.locator('#audit').screenshot({path:'atlas-turn-'+i+'.png'});
 if(errs.length)throw Error(errs.join('\n'));res.push(rows);await p.close();
 }
 for(let j=0;j<6;j++) {
   const a=res[0][j],b=res[1][j];
   if(a.kind==='turn'){
    if(!a.steps.every(([s])=>s==='idle')||!b.steps.every(([s])=>s==='walk')||new Set(b.steps.map(x=>x[1])).size<6)throw Error(JSON.stringify([a,b]));
   }else if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify([a,b]));
 }
 fs.writeFileSync('atlas-turn.json',JSON.stringify(res,null,2));console.log('6 matched, both sides, no knockback or forward changes');
}finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
