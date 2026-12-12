'use strict';
// Natural bot match with M30 (af37_ates_elementali) and M37 (afn_el_arabali_topcu) in the player's deck.
// Real deck/hand/energy, real af330Command card plays (these two first), natural enemy AI, 40 ms engine steps with rendering.
// Captures canvas crops while each card's own special effect is live (M30 flame_wall travel, M37 ability_burst).
// usage: node yayin/rc1/m30m37_natural.cjs HTML OUTDIR [WIDTH] [SEED]
const fs = require('fs'), path = require('path'), { createServer } = require('http'), { chromium } = require('playwright');
const [file, outDir, width = '740', seed = '3101'] = process.argv.slice(2);
fs.mkdirSync(outDir, { recursive: true });
const marker = '})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const probe = `
window.__mm=(()=>{const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};const want={af37_ates_elementali:'flame_wall',afn_el_arabali_topcu:'ability_burst'};
 let seenFx=[],plays=[],ts=0;
 return {
  launch(seed){let r=seed>>>0;Math.random=()=>{r=(Math.imul(r,1664525)+1013904223)>>>0;return r/4294967296};
   window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
   profile.unlocked=profile.unlocked||{};for(const t of Object.keys(want))profile.unlocked[t]=true;
   const fill=(Array.isArray(preparedDeckTypes)?preparedDeckTypes:[]).filter(t=>!want[t]&&isUnlocked(t)).slice(0,10);preparedDeckTypes=['af37_ates_elementali','afn_el_arabali_topcu',...fill];try{if(Array.isArray(preparedDeckPresets))preparedDeckPresets[activeDeckPresetIndex]=[...preparedDeckTypes];profile.preparedDeckTypes=[...preparedDeckTypes];}catch(_){}
   try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();ts=performance.now();last=ts;lastPresentedFrame=ts;return {deck:preparedDeckTypes.slice(),battleDeck:Object.values(battleCardMap).map(c=>c.type),hand:battleHandSlots.map(id=>battleCardMap[id]&&battleCardMap[id].type),playing};},
  step(n){const caps=[];for(let j=0;j<n&&playing;j++){
    if(j%5===0){const full=battleHandSlots.map(id=>({id,t:battleCardMap[id]&&battleCardMap[id].type})).filter(c=>c.t),hand=full.filter(c=>af334CardCost(c.t,'ally')<=gold+1e-6);
      hand.sort((a,b)=>(want[b.t]?1:0)-(want[a.t]?1:0));const saving=full.some(h=>want[h.t]&&af334CardCost(h.t,'ally')-gold<=2.5);
      for(const c of hand){if(!want[c.t]&&saving&&gold<9.5)continue;const lane=[1,0,2][plays.length%3];const r=af330Command({type:'playCard',side:'ally',cardId:c.id,lane,x:.3});if(r&&r.ok!==false){plays.push({t:+elapsed.toFixed(2),type:c.t,lane});break;}}}
    ts+=40;tick(ts);stop();
    for(const f of af285Fx){if(!want[f.card]||f.k!==want[f.card])continue;const p=(elapsed-f.t0)/f.life;if(p<0||p>1)continue;
      const key=f.id+':'+Math.floor(p*4);if(seenFx.includes(key))continue;seenFx.push(key);
      const at=af285At(f.lane,f.k==='flame_wall'&&Number.isFinite(f.x1)?(f.x0+(f.x1-f.x0)*Math.min(1,p)):f.x0);
      caps.push({card:f.card,k:f.k,p:+p.toFixed(2),t:+elapsed.toFixed(2),team:f.team,lane:f.lane,x:at.x,y:at.y,px:at.px});}
    if(caps.length)break;}
   return {caps,elapsed:+elapsed.toFixed(2),playing,plays:plays.length};},
  result(){return {plays,elapsed:+elapsed.toFixed(2),playing,enemyHP:[...enemyHP],allyTowerHP:[...allyTowerHP],errors:(window.__arenaForgeTickErrors||0)+(window.__afDrawErrors||0)}}
 };})();`;
(async () => {
  const src = fs.readFileSync(file, 'utf8'); if (src.split(marker).length !== 2) throw Error('marker');
  const page = src.replace(marker, probe + marker);
  const s = createServer((q, r) => { r.setHeader('Content-Type', 'text/html; charset=utf-8'); r.end(page); }); await new Promise(r => s.listen(0, '127.0.0.1', r));
  const b = await chromium.launch({ args: ['--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu'] });
  const log = { file: path.basename(file), width: +width, seed: +seed, captures: [] };
  try {
    const p = await b.newPage({ viewport: { width: +width, height: 360 }, deviceScaleFactor: 2 }); const pe = [];
    p.on('pageerror', e => pe.push(String(e).slice(0, 200)));
    await p.addInitScript(() => { localStorage.setItem('afpFtueOffV1', '1'); localStorage.setItem('arenaForgeProSettingsV274', JSON.stringify({ lowGraphics: false, sound: false, music: false })); });
    await p.route(/https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); if (p.routeWebSocket) await p.routeWebSocket(/.*/, w => w.close());
    await p.goto('http://127.0.0.1:' + s.address().port, { waitUntil: 'domcontentloaded', timeout: 120000 });
    await p.waitForFunction(() => window.afp309BootReady && window.__mm, null, { timeout: 120000 });
    const btn = p.locator('button[data-act="guest"]').first(); await btn.waitFor({ state: 'visible' }); await btn.click(); await btn.waitFor({ state: 'hidden' });
    log.launch = await p.evaluate(sd => __mm.launch(sd), +seed);
    for (let k = 0; k < 400; k++) {
      const st = await p.evaluate(() => __mm.step(40));
      for (const c of st.caps) {
        const w = Math.max(140, c.px * 3.2), h = Math.max(110, c.px * 2.2);
        const clip = { x: Math.max(0, c.x - w / 2), y: Math.max(0, c.y - h * .75), width: w, height: h };
        const name = `${c.card === 'af37_ates_elementali' ? 'M30' : 'M37'}-${c.k}-p${String(c.p).replace('.', '')}-t${c.t}.png`;
        await p.screenshot({ path: path.join(outDir, name), clip }); c.file = name; log.captures.push(c);
      }
      if (!st.playing) break;
    }
    log.result = await p.evaluate(() => __mm.result()); log.pageErrors = pe;
    await p.screenshot({ path: path.join(outDir, 'end.png') });
  } finally { fs.writeFileSync(path.join(outDir, 'log.json'), JSON.stringify(log, null, 1)); await b.close(); s.close(); }
  console.log(JSON.stringify({ captures: log.captures.length, byCard: log.captures.reduce((o, c) => (o[c.card] = (o[c.card] || 0) + 1, o), {}), result: log.result }));
})().catch(e => { console.error(e); process.exit(1); });
