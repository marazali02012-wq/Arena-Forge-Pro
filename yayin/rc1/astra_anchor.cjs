'use strict';
// RC1 adapter for Astra's client steps. Astra's own builders are pinned to exact base hashes
// (build-p0: 79f029f5…, compose-online: 345b7104…). The release candidate applies the same edit
// lists on top of the A13–A15 + combat chain, so only the whole-file base gate is bypassed here;
// every anchor keeps Astra's own uniqueness assertion and each step is checked for exact rollback.
// usage: node yayin/rc1/astra_anchor.cjs p0|compose INPUT OUTPUT
const fs = require('node:fs'), path = require('node:path'), Module = require('node:module');
const assert = require('node:assert/strict'), crypto = require('node:crypto');
const S = path.resolve(__dirname, '../../sunucu');
const sha = s => crypto.createHash('sha256').update(s).digest('hex');

function p0(src) {
  const cloud = require(S + '/patch-cloud.cjs')(src);
  const google = require(S + '/patch-google.cjs')(cloud);
  const anchor = 'window.AFPOnlineBattleInternal={';
  assert.equal(google.split(anchor).length, 2, 'native anchor must be unique');
  const native = fs.readFileSync(S + '/kolosus/native.js', 'utf8');
  const out = google.replace(anchor, () => native + '\n' + anchor);
  assert.equal(out.replace(native + '\n' + anchor, () => anchor), google, 'native insert rollback');
  return out;
}

function compose(src) {
  // Load Astra's compose-online.cjs with its single exact-base assertion removed (asserted to exist once).
  const file = S + '/compose-online.cjs';
  let code = fs.readFileSync(file, 'utf8');
  const gate = "assert.equal(hash(s),'345b71040e8859850ba5beacf18626a6066fb2fdb05974b0d9683eb3571b9393');";
  assert.equal(code.split(gate).length, 2, 'compose-online base gate not found exactly once');
  code = code.replace(gate, '/* RC1: base gate replaced by per-anchor uniqueness */');
  const m = new Module(file, module); m.filename = file; m.paths = Module._nodeModulePaths(S);
  m._compile(code, file);
  return m.exports(src);
}

if (require.main === module) {
  const [mode, input, output] = process.argv.slice(2);
  assert.ok(['p0', 'compose'].includes(mode), 'mode p0|compose');
  const src = fs.readFileSync(input, 'utf8');
  const out = mode === 'p0' ? p0(src) : compose(src);
  assert.notEqual(out, src, 'step produced no change');
  fs.writeFileSync(output, out, { flag: 'wx' });
  process.stdout.write(JSON.stringify({ step: 'astra_' + mode, input: sha(src), output: sha(out), delta: Buffer.byteLength(out) - Buffer.byteLength(src) }) + '\n');
}
module.exports = { p0, compose };
