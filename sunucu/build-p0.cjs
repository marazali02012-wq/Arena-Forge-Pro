'use strict';
const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const digest=content=>crypto.createHash('sha256').update(content).digest('hex');
function build(src){
 assert.equal(digest(src),'79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73');
 const cloud=require('./patch-cloud.cjs')(src);
 const google=require('./patch-google.cjs')(cloud);
 const anchor='window.AFPOnlineBattleInternal={';
 assert.equal(google.split(anchor).length,2);
 const native=fs.readFileSync(__dirname+'/kolosus/native.js','utf8');
 const output=google.replace(anchor,()=>native+'\n'+anchor);
 assert.equal(output.replace(native+'\n'+anchor,()=>anchor),google);
 return output;
}
module.exports=build;
if(require.main===module){
 const output=build(fs.readFileSync(process.argv[2],'utf8'));
 fs.writeFileSync(process.argv[3],output,{flag:'wx',mode:0o600});
 assert.equal(digest(fs.readFileSync(process.argv[3])),digest(output));
 console.log(digest(output));
}
