'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');

const [reference, candidate] = process.argv.slice(2).map(file => JSON.parse(fs.readFileSync(file, 'utf8')));
assert.equal(reference.length, 8);
assert.equal(candidate.length, 8);
for (const [index, battle] of candidate.entries()) {
  assert.deepEqual(battle, reference[index], battle.label + ' changed a combat or sprite trace');
  assert.ok(battle.trace.some(row => row.hits.length === 1), battle.label + ' did not execute the dive');
  assert.deepEqual(battle.errors, []);
  console.log(battle.label, battle.trace.length, 'matching real battle ticks');
}
console.log('KOR_VALLEY_VISUAL_ONLY_PARITY_PASS');
