'use strict';
// RC P2 full-frame pixel equivalence: the same paused battle frame drawn with the P2 clip off and on (test copy with the
// window.__afP2Off toggle), whole game canvas compared. Time, Date and Math.random are frozen and particles restored, so the
// frame is drawn from identical state; an off/on/off sequence also proves the off frame is reproducible.
// Checkpoints during a real-time 36-unit crowded arena battle (all 59 types), trophy-arena vibrance on and off.
// usage: node yayin/rc1/pixeq_p2.cjs P2_TEST_HTML OUT.json [WIDTH] [PNG_DIR]
const fs = require('fs'), path = require('path'), { createServer } = require('http'), { chromium } = require('playwright');
const [file, out, width = '740', pngDir = ''] = process.argv.slice(2);
const marker = '})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const rtProbe = fs.readFileSync(path.join(__dirname, 'perf_rt.cjs'), 'utf8').split('const probe = `')[1].split('`;\nfunction rendererRssMB')[0];
const probe = rtProbe + `
window.__p2ab=(vibrance,savePng)=>{
 const cv=ctx.canvas,W2=cv.width,H2=cv.height;const pn=performance.now.bind(performance),dn=Date.now,mr=Math.random;const T0=pn(),D0=dn();
 const sp=particles.map(p=>({...p}));const oldV=window.__AFP_TROPHY_ARENA_VIBRANCE;window.__AFP_TROPHY_ARENA_VIBRANCE=vibrance;
 const grab=off=>{let x=12345;window.__afP2Off=off;performance.now=()=>T0;Date.now=()=>D0;Math.random=()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296};
  try{draw(0)}finally{performance.now=pn;Date.now=dn;Math.random=mr;particles.length=0;particles.push(...sp.map(p=>({...p})));}return ctx.getImageData(0,0,W2,H2).data};
 try{for(let i=0;i<16;i++)grab(true);
  const a=grab(true),b=grab(false),a2=grab(true),b2=grab(false);
  const cmp=(p,q)=>{let d=0,m=0,o=0;for(let i=0;i<p.length;i+=4){const v=Math.max(Math.abs(p[i]-q[i]),Math.abs(p[i+1]-q[i+1]),Math.abs(p[i+2]-q[i+2]),Math.abs(p[i+3]-q[i+3]));if(v){d++;if(v>m)m=v;if(v>8)o++}}return{diffPixels:d,maxChannelDiff:m,over8:o}};
  let nonEmpty=0;for(let i=3;i<a.length;i+=4)if(a[i])nonEmpty++;
  const r={vibrance,W:W2,H:H2,nonTransparent:nonEmpty,units:units.filter(u=>u.hp>0).length,skinDraws:AF321.diag&&AF321.diag.cpuSkinDraws,
   offVsOn:cmp(a,b),offVsOff:cmp(a,a2),onVsOn:cmp(b,b2)};
  if(savePng){const c2=document.createElement('canvas');c2.width=W2;c2.height=H2;const g=c2.getContext('2d');g.putImageData(new ImageData(new Uint8ClampedArray(a),W2,H2),0,0);r.pngOff=c2.toDataURL('image/png');g.putImageData(new ImageData(new Uint8ClampedArray(b),W2,H2),0,0);r.pngOn=c2.toDataURL('image/png');}
  return r;
 }finally{window.__afP2Off=false;window.__AFP_TROPHY_ARENA_VIBRANCE=oldV;}
};`;
(async () => {
  const src = fs.readFileSync(file, 'utf8'); if (src.split(marker).length !== 2) throw Error('marker');
  if (!src.includes('window.__afP2Off!==true')) throw Error('not the P2 test copy (needs --test-toggle build)');
  const page = src.replace(marker, probe + marker);
  const types = JSON.parse(process.env.RT_TYPES || '[]');
  const s = createServer((q, r) => { r.setHeader('Content-Type', 'text/html; charset=utf-8'); r.end(page); }); await new Promise(r => s.listen(0, '127.0.0.1', r));
  const b = await chromium.launch({ args: ['--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu'] });
  const res = { file: path.basename(file), width: +width, checkpoints: [] };
  try {
    const p = await b.newPage({ viewport: { width: +width, height: 360 }, deviceScaleFactor: 1 }); const pe = [];
    p.on('pageerror', e => pe.push(String(e).slice(0, 200)));
    await p.addInitScript(() => { localStorage.setItem('afpFtueOffV1', '1'); localStorage.setItem('arenaForgeProSettingsV274', JSON.stringify({ lowGraphics: false, sound: false, music: false })); });
    await p.route(/https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); if (p.routeWebSocket) await p.routeWebSocket(/.*/, w => w.close());
    await p.goto('http://127.0.0.1:' + s.address().port, { waitUntil: 'domcontentloaded', timeout: 120000 });
    await p.waitForFunction(() => window.afp309BootReady && window.__rt && window.__p2ab, null, { timeout: 120000 });
    const btn = p.locator('button[data-act="guest"]').first(); await btn.waitFor({ state: 'visible' }); await btn.click(); await btn.waitFor({ state: 'hidden' });
    await p.waitForTimeout(6000);
    for (const sec of [4, 9, 16]) {
      // a fresh real-time crowd battle of `sec` seconds, then the paused frame is compared
      await p.evaluate(([sec, t]) => __rt.run(sec, t), [sec, types]);
      for (const vib of [true, false]) {
        const r = await p.evaluate(([v, sv]) => __p2ab(v, sv), [vib, !!pngDir && sec === 16]);
        if (r.pngOff && pngDir) { fs.mkdirSync(pngDir, { recursive: true }); for (const k of ['pngOff', 'pngOn']) { fs.writeFileSync(path.join(pngDir, `p2-${width}-${sec}s-vib${vib ? 1 : 0}-${k.slice(3).toLowerCase()}.png`), Buffer.from(r[k].split(',')[1], 'base64')); delete r[k]; } }
        r.battleSeconds = sec; res.checkpoints.push(r); console.log(JSON.stringify(r));
      }
    }
    res.pageErrors = pe;
    res.pass = res.checkpoints.every(c => c.offVsOn.diffPixels === 0 && c.offVsOff.diffPixels === 0 && c.onVsOn.diffPixels === 0) && !pe.length;
    fs.writeFileSync(out, JSON.stringify(res, null, 1)); console.log('PASS', res.pass);
  } finally { await b.close(); s.close(); }
})().catch(e => { console.error(e); process.exit(1); });
