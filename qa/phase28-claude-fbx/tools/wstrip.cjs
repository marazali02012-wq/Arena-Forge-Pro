'use strict';
// World-fixed strip: fixed crop window; a planted foot must stay on the grey world marker.
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,outPng,type,every='2',count='32',start='80']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
(async()=>{let s=fs.readFileSync(file,'utf8').replace(marker,fs.readFileSync(__dirname+'/footlab.js','utf8')+marker);const a=' window.AFNewMinions = Object.freeze({has, draw,';if(s.split(a).length===2)s=s.replace(a,' window.__afnQA={geometry,get,ready,manifest,motion};'+a);{const b2='   const sprite = drawFrame(ctx, type, useSpecial';if(s.split(b2).length===2)s=s.replace(b2,'   st.qaS=state;st.qaF=frame;st.qaCand=!!candidateAtlas;st.qaExtra=JSON.stringify({moving,aa:+attackAge.toFixed(2),rw:realWind,hr:hurtRecent,eng:!!u._afEng,wa:u._af290WindAt||0,dist:+distance.toFixed(5),lane:u.lane===st.lane});\n'+b2);else{const b3='   const afFLx =';s=s.replace(b3,'   st.qaS=state;st.qaF=frame;st.qaCand=!!candidateAtlas;st.qaExtra=JSON.stringify({moving,aa:+attackAge.toFixed(2),rw:realWind,hr:hurtRecent,eng:!!u._afEng,wa:u._af290WindAt||0,dist:+distance.toFixed(5),lane:u.lane===st.lane});\n'+b3);}}
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(s);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-webgl','--disable-gpu']});
 try{const p=await b.newPage({viewport:{width:800,height:360},deviceScaleFactor:2});await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');window.__wsFeet=true;});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.footLab,null,{timeout:120000});
  const btn=p.locator('button[data-act="guest"]').first();await btn.click();await btn.waitFor({state:'hidden'});
  await p.evaluate(t=>{try{AFNewMinions.preload(t,true)}catch(_){}},type);await p.waitForTimeout(800);await p.evaluate(t=>footLab.run(t,'ally',30),type);await p.waitForTimeout(300);
  const r=await p.evaluate(([t,every,count,start])=>{window.__ws={every,count,start,frames:[],win:null};const res=footLab.run(t,'ally',start+every*count+2);const o=window.__ws;window.__ws=null;return {res,frames:o.frames,trace:o.trace};},[type,+every,+count,+start]);
  const html='<body style="margin:0;background:#fff;display:flex;flex-wrap:wrap">'+r.frames.map((u,i)=>'<div style="position:relative;width:25%"><img src="'+u+'" style="width:100%;display:block"><span style="position:absolute;left:2px;top:0;font:10px sans-serif">'+i+'</span></div>').join('')+'</body>';
  const q=await b.newPage({viewport:{width:1600,height:900}});await q.setContent(html);await q.waitForTimeout(300);await q.screenshot({path:outPng,fullPage:true});console.log(JSON.stringify(r.trace||[]));
 }finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exitCode=1});
