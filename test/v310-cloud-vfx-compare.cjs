'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');

const [reference, candidate] = process.argv.slice(2).map(file => JSON.parse(fs.readFileSync(file, 'utf8')));
const seen = new Set();
const physics = ({atlasFrames, label, vis, ...row}) => row;

assert.equal(reference.length, 8);
assert.equal(candidate.length, 8);
for (const [index, test] of candidate.entries()) {
  const base = reference[index];
  assert.equal(test.label, base.label);
  assert.deepEqual(test.init, base.init);
  assert.deepEqual(test.trace.map(physics), base.trace.map(physics), test.label);
  assert.ok(base.trace.every(row => row.atlasFrames.length === 0));
  assert.deepEqual(test.trace.map(row => row.vis), base.trace.map(row => row.vis), 'character size/position');
  const enemy = test.label.includes('-enemy-');
  const painted = test.trace.flatMap(row => row.atlasFrames);
  assert.ok(painted.some(({frame}) => frame < 4), 'takeoff');
  assert.ok(painted.some(({frame}) => frame >= 4 && frame < 8), 'dash');
  assert.ok(painted.some(({frame}) => frame >= 8), 'impact and fade');
  assert.ok(painted.every(({x,y,alpha,flip}) => Number.isFinite(x) && Number.isFinite(y) && alpha>0 && flip===enemy), test.label);
  for (const row of test.trace.filter(row => row.air)) {
    if(enemy) assert.ok(row.atlasFrames.every(({frame}) => frame < 4), 'enemy aircraft must stay hidden');
  }
  if(!enemy) assert.ok(test.trace.some(row => row.air && row.atlasFrames.some(({frame}) => frame >= 4)), 'friendly air cue');
  for (const {frame} of painted) seen.add(frame);
  console.log(test.label, painted.length, 'painted WebP frames');
}
assert.deepEqual([...seen].sort((a,b)=>a-b), Array.from({length:12}, (_,i)=>i));
console.log('M06_CLOUD_VFX_PARITY_PASS');
