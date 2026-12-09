const assert=require('node:assert/strict'),{scaleField}=require(process.env.QA_CLIENT||'./client.cjs');
assert.equal(typeof scaleField,'function','no browser field projection');
assert.deepEqual(scaleField([{id:5,lane:2,x:.4}],800,240),[{id:5,x:333,y:200}]);
assert.deepEqual(scaleField([{id:5,lane:0,x:.4}],740,240),[{id:5,x:308,y:40}]);
assert.throws(()=>scaleField([{id:5,lane:3,x:.4}],740,240));
console.log('PASS responsive field projection');
