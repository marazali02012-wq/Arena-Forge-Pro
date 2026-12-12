'use strict';
// RC1 P1 pixel equivalence: every cached cell drawn from the ImageBitmap cache vs the original sprite-sheet Image,
// same context state (smoothing low/high), same destination rectangle, both facings, several scales.
// usage: node yayin/rc1/pixeq_p1.cjs P1_HTML OUT.json
const fs = require('fs'), { createServer } = require('http'), { chromium } = require('playwright');
const [file, out] = process.argv.slice(2);
const marker = '})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe = `
window.__pix=()=>new Promise(async resolve=>{
 const sheets=[];
 const add=(name,im,cols,cw,ch,scales)=>{if(im&&im.complete&&im.naturalWidth)sheets.push({name,im,cols,cw,ch,scales})};
 add('A13',afA13Sprite,4,256,256,[.30,.37,.45]);add('A14',afA14Sprite,4,384,384,[.25,.31,.38]);add('A15',afA15Sprite,4,384,384,[.25,.31,.38]);
 for(const k of AF285_LIBKEYS){const e=AF285_FXLIB[k],im=af285FxImg(k);add('fx:'+k,im,e.meta.cols,e.meta.fw,e.meta.fh,[.4,.7]);}
 for(let i=0;i<AFP298_SHEETS.length;i++){const im=afp298Img(i);if(im)add('sheet:'+i,im,4,im.naturalWidth/4,im.naturalHeight/4,[.6,.9]);}
 // each sheet is warmed right before its own comparisons (the cache has an LRU budget, so warming all at once could evict)
 const ready=async s=>{const t0=performance.now();while(!window.__afP1Cell(s.im,0,s.cols,s.cw,s.ch)&&performance.now()-t0<20000)await new Promise(r=>setTimeout(r,50));};
 const c1=document.createElement('canvas'),c2=document.createElement('canvas');c1.width=c2.width=420;c1.height=c2.height=420;
 const opt=window.__pixGpu?{}:{willReadFrequently:true},g1=c1.getContext('2d',opt),g2=c2.getContext('2d',opt);
 const rows=[];let total=0,identical=0,maxDiff=0,diffPix=0,allPix=0,over8=0;
 for(const s of sheets){await ready(s);const n=Math.floor(s.im.naturalHeight/s.ch)*s.cols;const cells=[...new Set([0,Math.floor(n/3),Math.floor(2*n/3),n-1])];
  for(const cell of cells)for(const sc of s.scales)for(const q of ['low','high'])for(const flip of [1,-1]){
   const b=window.__afP1Cell(s.im,cell,s.cols,s.cw,s.ch);if(!b){rows.push({name:s.name,cell,missing:true});continue;}
   const dw=s.cw*sc,dh=s.ch*sc,dx=-dw/2,dy=-dh*.85;
   for(const [g,src,sx,sy] of [[g1,s.im,(cell%s.cols)*s.cw,Math.floor(cell/s.cols)*s.ch],[g2,b,0,0]]){
     g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,420,420);g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality=q;
     g.translate(210.37,330.61);g.scale(flip,1);g.globalAlpha=.93;g.drawImage(src,sx,sy,s.cw,s.ch,dx,dy,dw,dh);g.restore();}
   const a=g1.getImageData(0,0,420,420).data,bb=g2.getImageData(0,0,420,420).data;let d=0,m=0,o=0;
   for(let i=0;i<a.length;i+=4){const x=Math.max(Math.abs(a[i]-bb[i]),Math.abs(a[i+1]-bb[i+1]),Math.abs(a[i+2]-bb[i+2]),Math.abs(a[i+3]-bb[i+3]));if(x){d++;if(x>m)m=x;if(x>8)o++;}}
   total++;if(!d)identical++;if(m>maxDiff)maxDiff=m;diffPix+=d;over8+=o;allPix+=420*420;
   if(d)rows.push({name:s.name,cell,sc,q,flip,diffPixels:d,maxChannelDiff:m,over8:o});
  }}
 resolve({mode:window.__pixGpu?'gpu-swiftshader':'software',sheets:sheets.length,cases:total,identical,maxChannelDiff:maxDiff,diffPixelRatio:+(diffPix/allPix).toFixed(8),pixelsOver8:over8,nonIdentical:rows.filter(r=>!r.missing).slice(0,40),missing:rows.filter(r=>r.missing).length,cells:window.__afP1Cell.stats()});
});`;
(async () => {
  const src = fs.readFileSync(file, 'utf8'); if (src.split(marker).length !== 2) throw Error('marker');
  const page = src.replace(marker, probe + marker);
  const s = createServer((q, r) => { r.setHeader('Content-Type', 'text/html; charset=utf-8'); r.end(page); }); await new Promise(r => s.listen(0, '127.0.0.1', r));
  const gpu = !!process.env.PIX_GL;
  const b = await chromium.launch({ args: gpu ? ['--no-sandbox', '--disable-dev-shm-usage', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] : ['--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu'] });
  try {
    const p = await b.newPage({ viewport: { width: 740, height: 360 } });
    await p.addInitScript(g => { localStorage.setItem('afpFtueOffV1', '1'); window.__pixGpu = g; }, gpu);
    await p.route(/https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
    await p.goto('http://127.0.0.1:' + s.address().port, { waitUntil: 'domcontentloaded', timeout: 120000 });
    await p.waitForFunction(() => window.afp309BootReady && window.__pix && window.__afP1Cell, null, { timeout: 120000 });
    await p.waitForTimeout(3000);
    const r = await p.evaluate(() => __pix()); fs.writeFileSync(out, JSON.stringify(r, null, 1));
    console.log(JSON.stringify({ mode: r.mode, sheets: r.sheets, cases: r.cases, identical: r.identical, maxChannelDiff: r.maxChannelDiff, diffPixelRatio: r.diffPixelRatio, pixelsOver8: r.pixelsOver8, missing: r.missing, cells: r.cells }));
  } finally { await b.close(); s.close(); }
})().catch(e => { console.error(e); process.exit(1); });
