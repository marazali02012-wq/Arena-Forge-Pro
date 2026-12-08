const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function getGuard(file) {
 const html=fs.readFileSync(file,'utf8');
 const matches=html.match(/\s+(?:if\(portrait.getAttribute\('src'\)!==visualPortrait\))?portrait.src=visualPortrait;portrait.loading='lazy';/g);
 assert.equal(matches?.length,1);return matches[0];
}
function run(file){
 let old=null,n=0;
 const portrait={getAttribute(k){assert.equal(k,'src');return old;},set src(v){old=v;n++;}};
 const env={portrait,visualPortrait:'image-1'}; const counts=[];
 for(const v of ['image-1','image-1','image-2','image-2']){
  env.visualPortrait=v;vm.runInNewContext(getGuard(file),env);
  assert.equal(old,v);assert.equal(portrait.loading,'lazy');counts.push(n);
 }
 return counts;
}
assert.deepEqual(run(process.argv[2]),[1,2,3,4]);
assert.deepEqual(run(process.argv[3]),[1,1,2,2]);
console.log('4/4 values correct; unchanged URL no longer assigned');
