'use strict';
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file]=process.argv.slice(2);
(async()=>{let s=fs.readFileSync(file,'utf8');const a=' window.AFNewMinions = Object.freeze({has, draw,';s=s.replace(a,' window.__afnQA={geometry,get,ready,manifest,motion};'+a);
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(s);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-webgl','--disable-gpu']});
 try{const p=await b.newPage({viewport:{width:800,height:360}});await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});await p.waitForFunction(()=>window.afp309BootReady&&window.__afnQA,null,{timeout:120000});
  await p.evaluate(()=>AFNewMinions.preload('afn_gece_yirticisi',true));await p.waitForTimeout(3000);
  const r=await p.evaluate(()=>{const img=__afnQA.get('afn_gece_yirticisi','walk');const c=document.createElement('canvas');c.width=240;c.height=240;const g=c.getContext('2d',{willReadFrequently:true});const out=[];
   for(let f=0;f<32;f++){g.clearRect(0,0,240,240);g.drawImage(img,(f%8)*240,Math.floor(f/8)*240,240,240,0,0,240,240);const d=g.getImageData(0,0,240,240).data;let ym=-1;
    for(let y=239;y>=0&&ym<0;y--)for(let x=0;x<240;x++)if(d[(y*240+x)*4+3]>140){ym=y;break;}
    const xs=[];for(let y=ym;y>=ym-5;y--)for(let x=0;x<240;x++)if(d[(y*240+x)*4+3]>140)xs.push(x);xs.sort((a,b)=>a-b);const cl=[];let s=xs[0],q=xs[0];for(const x of xs.slice(1)){if(x-q>5){cl.push(+((s+q)/2).toFixed(1));s=x;}q=x;}cl.push(+((s+q)/2).toFixed(1));out.push({ym,cl});}
   return {w:img.naturalWidth,out};});
  console.log(JSON.stringify(r));
 }finally{await b.close();server.close();}})().catch(e=>{console.error(e);process.exitCode=1});
