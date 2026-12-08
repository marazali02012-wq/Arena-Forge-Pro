// Isolated server candidate; never writes to the source or an existing output.
const fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path');
const assert=require('node:assert/strict');
const {apply,oldStart,newStart,oldLeave,newLeave,replaceOnce}=require('./patch.cjs');
const [src,dst]=process.argv.slice(2);
assert(src&&dst&&path.resolve(src)!==path.resolve(dst)&&!fs.existsSync(dst),'Refusing overwrite');
const a=fs.readFileSync(src);
const sha=crypto.createHash('sha1').update(`blob ${a.length}\0`).update(a).digest('hex');
assert.equal(sha,'324d891a17a559e8013bcda0c88279010cd46fa1','Unexpected original Git blob');
const original=a.toString('utf8'),candidate=apply(original);
assert.equal(replaceOnce(replaceOnce(candidate,newLeave,oldLeave),newStart,oldStart),original);
fs.writeFileSync(dst,candidate,{flag:'wx'});
console.log(crypto.createHash('sha256').update(candidate).digest('hex'));
