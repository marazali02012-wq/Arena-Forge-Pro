'use strict';
// Offline batch of AF321 poses. Feed the output to pack.py before using it as an atlas.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { createHash } = require('node:crypto');
const { createServer } = require('node:http');
const { chromium } = require('playwright');

const [source, cacheRoot, unit = 'af37_kilicli_asker', ...extra] = process.argv.slice(2);
assert(source && cacheRoot && !extra.length && /^[a-z][a-z0-9_]+$/.test(unit),
  'usage: node bake.cjs index.html cache-dir [AF321-unit-id]');
const sizes = { idle: 12, walk: 48, attack: 16, hurt: 12 };
const sequence = Object.entries(sizes).flatMap(([state, count]) =>
  Array.from({ length: count }, (_, index) => [state, index]));
const digest = data => createHash('sha256').update(data).digest('hex');
const input = fs.readFileSync(source);
const sourceHash = digest(input);
assert([
  'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c',
  '933c503121fca1a266200c14ed9b232448230d1c0f5e9f530eb064ba2951d3fc',
  '098b65b0485613dc47774fea934df1bbfcbd440f8b8d5c377391bc4cf6ca72b1'
].includes(sourceHash), 'unexpected Phase 28 source');

async function bake() {
  const browser = await chromium.launch({ executablePath: process.env.ARENA_CHROMIUM });
  const server = createServer((req, res) => {
    if (req.url !== '/') return res.writeHead(404).end();
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }).end(input);
  });
  let staging;
  try {
    const inputs = {
      source: sourceHash,
      recipe: digest(fs.readFileSync(__filename)),
      unit,
      renderer: browser.version(),
      playwright: require('playwright/package.json').version
    };
    const key = digest(JSON.stringify(inputs));
    const dest = path.join(cacheRoot, key);
    const manifest = path.join(dest, 'manifest.json');
    if (fs.existsSync(manifest)) {
      const cached = JSON.parse(fs.readFileSync(manifest, 'utf8'));
      assert.deepEqual(cached.inputs, inputs);
      assert.deepEqual(cached.frames.map(({ state, index }) => [state, index]), sequence);
      for (const { state, index, sha } of cached.frames) {
        assert(['idle', 'walk', 'attack', 'hurt'].includes(state) && Number.isInteger(index));
        assert.equal(digest(fs.readFileSync(path.join(dest, `${state}-${index}.png`))), sha);
      }
      console.log('CACHE_HIT', dest);
      return;
    }

    await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
    const url = `http://127.0.0.1:${server.address().port}/`;
    const page = await browser.newPage({ serviceWorkers: 'block' });
    const errors = [];
    page.on('pageerror', err => errors.push(String(err)));
    await page.route('**/*', route => route.request().url() === url ? route.continue() : route.abort());
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 120000 });
    await page.waitForFunction(() => window.afp309BootReady && typeof AF321 !== 'undefined', null, { timeout: 90000 });
    // The roster's rig textures load asynchronously. Separate rig loading from the shape gate.
    await page.waitForFunction(id => AF321.get(id), unit, { timeout: 15000 });
    const result = await page.evaluate(({ unit, sizes, contact }) => {
      const rig = AF321.get(unit);
      if (rig.name !== unit || !rig.mesh || !rig.restLeg || rig.rig.quad || rig.rig.wings ||
          !['slash', 'bash', 'stab', 'thrust', 'smash'].includes(rig.rig.atk)) {
        throw Error(`${unit} is outside the AF321 grounded melee bake profile`);
      }
      const canvas = document.createElement('canvas');
      const width = canvas.width = 320, height = canvas.height = 224;
      const anchor = [160, 172], bodyHeight = 128;
      const walkSpeedRatio = 1.30; // Phase 28 M01, 740px centre-lane representative speed.
      const context = canvas.getContext('2d');
      const k = bodyHeight / rig.Hs;
      // The isolated attack preview never enters walking stance, so no sole calibration is used.
      if (contact && !rig.footSole) rig.footSole = { g: rig.groundY, o: [0, 0] };
      const frames = [];
      for (const [state, count] of Object.entries(sizes)) {
        for (let index = 0; index < count; index++) {
          const phase = index / count;
          const attack = state === 'attack';
          const walking = state === 'walk';
          const t = attack || walking ? 0 : (state === 'hurt' ? .24 : 3.7) * phase;
          const pose = AF321.newState();
          pose.stunPh = 0;
          if (state === 'hurt') pose.hurtAt = 0;
          const tau = attack ? (index < 7 ? -1 + index / 7 : (index - 7) / 8) : null;
          const matrix = AF321.pose(rig, pose, {
            t, dt: 0, X: anchor[0], facing: 1, vCss: walkSpeedRatio * bodyHeight, pxCss: bodyHeight, k,
            eng: attack, cd: 0, period: 1.03, hits: 0, hitAt: -99,
            flash: 0, hp: 100, stun: false, ranged: false, flight: .12,
            dead: false, deathT: 0, cls: 'hero', lunge: 0,
            ...(contact && attack ? { m01Contact: { X: anchor[0], Y: anchor[1], sx: k * rig.rig.f, k, squadBack: 0 } } : {}),
            dbg: { tau, wW: walking ? 1 : 0, wE: attack ? 1 : 0, p: phase }
          });
          const view = AF321.view(rig, ...anchor, k, rig.rig.f);
          AF321.begin();
          context.clearRect(0, 0, width, height);
          if (!AF321.skin2D(context, rig, matrix, view, 1, null, null, {}, [pose.P.cx, pose.P.cy])) {
            throw Error(`missing weighted mesh in ${state}-${index}`);
          }
          const feet = AF321.BONES.SH.map((bone, i) => {
            const rest = rig.rig[i ? 'fR' : 'fL'];
            const [x, y] = AF321.apply(matrix, bone * 6, rest[0], rest[1]);
            return [view[0] * x + view[4], view[3] * y + view[5]];
          });
          frames.push({ state, index, phase, tau, feet, tip: AF321.tipPoint(rig, matrix, view),
            png: canvas.toDataURL().split(',')[1] });
        }
      }
      return { width, height, anchor, bodyHeight, walkSpeedRatio, frames };
    }, { unit, sizes, contact: unit === 'af37_kilicli_asker' && sourceHash.startsWith('098b65b0') });
    assert.deepEqual(errors, []);
    fs.mkdirSync(cacheRoot, { recursive: true, mode: 0o700 });
    staging = fs.mkdtempSync(path.join(cacheRoot, '.building-'));
    for (const frame of result.frames) {
      const pixels = Buffer.from(frame.png, 'base64');
      fs.writeFileSync(path.join(staging, `${frame.state}-${frame.index}.png`), pixels);
      frame.sha = digest(pixels);
      delete frame.png;
    }
    fs.writeFileSync(path.join(staging, 'manifest.json'), JSON.stringify({ inputs, ...result }, null, 2));
    try {
      fs.renameSync(staging, dest);
    } catch (error) {
      if (!['EEXIST', 'ENOTEMPTY'].includes(error.code)) throw error;
      // An identical concurrent build won. Keep its published files only if every byte agrees.
      for (const file of fs.readdirSync(staging)) {
        assert.deepEqual(fs.readFileSync(path.join(dest, file)), fs.readFileSync(path.join(staging, file)));
      }
    }
    console.log('BAKED', dest);
  } finally {
    if (staging) fs.rmSync(staging, { recursive: true, force: true });
    await browser.close();
    server.close();
  }
}

bake().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
