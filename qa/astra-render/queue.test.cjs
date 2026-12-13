// Check snapshots and reuse against actual AF321 source without creating a GL context.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');

function allocations(path) {
  const html = fs.readFileSync(path, 'utf8');
  const start = html.indexOf('function begin(){queue.length=0;');
  const end = html.indexOf('const boneBuf=', start);
  assert(start > 0 && end > start);
  const scope = {queue:[], af318SkinBegin() {}, afBulkCanvasBudget:0};
  vm.runInNewContext(html.slice(start,end),scope);
  const storage = new Set();
  const M = new Float32Array(90);
  for(let frame=0;frame<60;frame++){
    scope.begin();
    for(let i=0;i<24;i++){
      M.fill(frame*24+i);
      scope.push(null,M,null,1,null,null,null,i%2);
    }
    M.fill(-1);
    assert.equal(scope.queue.length,24);
    scope.queue.forEach(({M:pose,grip},i)=>{
      assert(pose.every(x=>x===frame*24+i));
      assert.equal(grip,Boolean(i%2));
      storage.add(pose.buffer);
    });
  }
  return storage.size;
}
assert.equal(allocations(process.argv[2]),1440);
assert.equal(allocations(process.argv[3]),24);
console.log('60 batches of 24 independent poses: 1440 -> 24 buffers');
