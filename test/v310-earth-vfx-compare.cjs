'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');

const [reference, candidate] = process.argv.slice(2).map(file => JSON.parse(fs.readFileSync(file, 'utf8')));
const mechanics = ({trail, ...tick}) => tick;
const frames = new Set();

assert.equal(reference.length, 8);
assert.equal(candidate.length, 8);
for (const [index, battle] of candidate.entries()) {
  const base = reference[index];
  assert.equal(battle.label, base.label);
  assert.deepEqual(battle.init, base.init);
  assert.deepEqual(battle.trace.map(mechanics), base.trace.map(mechanics), battle.label);
  assert.ok(base.trace.every(tick => tick.trail.length === 0));
  const friendly = battle.label.includes('-ally-');
  const width = Number(battle.label.split('-')[0]);
  let draws = 0;
  for (const tick of battle.trace) {
    for (const mark of tick.trail) {
      assert.ok(friendly && tick.buried, battle.label + ' painted outside friendly travel');
      const actualX = width * (.08 + .84 * tick.actor.x);
      assert.ok(Math.abs(actualX - mark.x) < 12 && Number.isFinite(mark.y));
      frames.add(mark.frame);
      draws++;
    }
  }
  if (friendly) assert.ok(draws >= 8, battle.label + ' no visible travel sequence');
  console.log(battle.label, draws, 'WebP draws');
}
assert.deepEqual([...frames].sort((a,b)=>a-b),[0,1,2,3,4,5,6,7]);
console.log('M07_EARTH_VFX_PARITY_PASS');
