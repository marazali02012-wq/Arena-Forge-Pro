'use strict';
// V328 isolated candidate only. No product/package update.
const fs=require('node:fs'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';
const OUT='01cf611934bbf3e883f61ff2ef1f4126d241b4a54776bee96978f73c84a3c3c4';
const ANCHOR='const af316Cuts=af316DepthCuts(af320Order);';
const hash=x=>createHash('sha256').update(x).digest('hex');
function patch(raw){
 assert(Buffer.isBuffer(raw)&&hash(raw)===BASE,'wrong exact R4 input');
 const text=raw.toString('utf8');assert(Buffer.from(text).equals(raw),'non-lossless input');
 assert.equal(text.split(ANCHOR).length,2);assert.equal(text.split('af316Cuts').length,2);assert.equal(text.split('af316DepthCuts').length,3);
 const at=raw.indexOf(ANCHOR),out=Buffer.concat([raw.subarray(0,at),raw.subarray(at+Buffer.byteLength(ANCHOR))]);
 assert.equal(hash(out),OUT);assert(Buffer.concat([out.subarray(0,at),Buffer.from(ANCHOR),out.subarray(at)]).equals(raw));
 return out;
}
if(require.main===module){const data=patch(fs.readFileSync(process.argv[2]));fs.writeFileSync(process.argv[3],data,{flag:'wx',mode:0o600});console.log(hash(data));}
module.exports={patch,BASE,OUT,ANCHOR};
