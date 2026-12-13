'use strict';
// Measure per-frame sole positions in each walk atlas; compute contact-foot backward excursion per cycle.
const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);
(async()=>{
 let src=fs.readFileSync(file,'utf8');const a=' window.AFNewMinions = Object.freeze({has, draw,';
 if(src.split(a).length!==2)throw Error('anchor');src=src.replace(a,' window.__afnQA={geometry,get,ready,manifest};'+a);
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(src);});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({args:['--no-sandbox','--disable-webgl','--disable-gpu']});
 try{const p=await b.newPage({viewport:{width:800,height:360}});
  await p.addInitScript(()=>{localStorage.setItem('afpFtueOffV1','1');});await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&window.__afnQA,null,{timeout:120000});
  const types=await p.evaluate(()=>Object.keys(__afnQA.geometry));
  await p.evaluate(ts=>ts.forEach(t=>{try{AFNewMinions.preload(t,true)}catch(_){}}),types);
  await p.waitForTimeout(4000);
  const res=await p.evaluate(types=>types.map(t=>{const Q=__afnQA,m=Q.geometry[t];const img=Q.get(t,'walk');
   if(!img||!Q.ready(img))return {t,err:'not ready'};
   const cols=m.cols,cellPx=img.naturalWidth/cols,af=cellPx/m.cell;
   const c=document.createElement('canvas');c.width=Math.ceil(cellPx);c.height=Math.ceil(cellPx);const g=c.getContext('2d',{willReadFrequently:true});
   const fr=[];
   for(let f=0;f<8;f++){g.clearRect(0,0,c.width,c.height);g.drawImage(img,(f%cols)*cellPx,Math.floor(f/cols)*cellPx,cellPx,cellPx,0,0,cellPx,cellPx);
    const d=g.getImageData(0,0,c.width,c.height).data,W=c.width;let ymax=-1;
    for(let y=c.height-1;y>=0&&ymax<0;y--)for(let x=0;x<W;x++)if(d[(y*W+x)*4+3]>140){ymax=y;break;}
    const band=Math.max(2,Math.round(3*af)),xs=[];
    for(let y=ymax;y>=ymax-band;y--)for(let x=0;x<W;x++)if(d[(y*W+x)*4+3]>140)xs.push(x);
    xs.sort((a,b)=>a-b);const cl=[];if(xs.length){let s=xs[0],q=xs[0];for(const x of xs.slice(1)){if(x-q>4*af){cl.push([(s+q)/2/af,(q-s)/af]);s=x;}q=x;}cl.push([(s+q)/2/af,(q-s)/af]);}
    // also per-foot lowest y: split body bottom region into left/right halves around mid
    // body centre x (opaque median) and per-half lowest band clusters
    let sx=0,sn=0;for(let y=0;y<c.height;y+=2)for(let x=0;x<W;x+=2)if(d[(y*W+x)*4+3]>140){sx+=x;sn++;}const mid=sn?sx/sn:W/2;
    const half=[[],[]];for(let h=0;h<2;h++){let ym=-1;for(let y=c.height-1;y>=0&&ym<0;y--)for(let x=(h?Math.floor(mid):0);x<(h?W:Math.floor(mid));x++)if(d[(y*W+x)*4+3]>140){ym=y;break;}
      if(ym<0)continue;const xs2=[];for(let y=ym;y>=ym-band;y--)for(let x=(h?Math.floor(mid):0);x<(h?W:Math.floor(mid));x++)if(d[(y*W+x)*4+3]>140)xs2.push(x);
      if(xs2.length)half[h]=[(xs2.reduce((a,b)=>a+b,0)/xs2.length)/af,ym/af];}
    fr.push({mid:mid/af,half,ymax:ymax/af,foot:m.walk[f][1],cl,sig:Array.from(d.filter((_,i)=>i%4===3&&i%(4*7)===3)).slice(0,4000)});}
   // distinct poses: mean abs alpha diff between consecutive frames
   const diffs=[];for(let f=0;f<8;f++){const A=fr[f].sig,B=fr[(f+1)%8].sig;let s2=0;for(let i=0;i<A.length;i++)s2+=Math.abs(A[i]-B[i]);diffs.push(+(s2/A.length).toFixed(1));}
   fr.forEach(x=>delete x.sig);
   return {t,height:m.height,stride:m.stride,hover:m.hover,cell:m.cell,iw:img.naturalWidth,ih:img.naturalHeight,diffs,fr};}),types);
  fs.writeFileSync(out,JSON.stringify(res,null,1));console.log('ok',res.length);
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
