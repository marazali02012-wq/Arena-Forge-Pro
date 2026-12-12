'use strict';
// QA-only reversible replacement. Accept only the verified RC1.2 base.
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
const BASE='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e';
const edits=[
 ["return o&&o.data&&rawProfile(o.data[KEY])?o.data:null;", "return o&&o.version===1&&o.uid===account(uid)&&o.data&&typeof o.data==='object'&&!Array.isArray(o.data)&&KEYS.every(k=>o.data[k]==null||typeof o.data[k]==='string')&&rawProfile(o.data[KEY])?o.data:null;"],
 ["if(localStorage.getItem(slotId(target)))throw new Error('Hedef hesabın yerel yedeği bozuk; güvenli geçiş durduruldu.');", "if(localStorage.getItem(slotId(target))!==null)throw new Error('Hedef hesabın yerel yedeği bozuk; güvenli geçiş durduruldu.');"]
];
function transform(src){assert.equal(hash(src),BASE,'Unexpected base hash');let out=src;for(const [a,b] of edits){assert.equal(out.split(a).length,2,'nonunique anchor');assert.ok(!out.includes(b));out=out.replace(a,()=>b)}let back=out;for(const [a,b] of [...edits].reverse()){assert.equal(back.split(b).length,2);back=back.replace(b,()=>a)}assert.equal(back,src);return out;}
module.exports={transform};
if(require.main===module){const [src,dst]=process.argv.slice(2);assert.ok(src&&dst);const out=transform(fs.readFileSync(src,'utf8'));fs.writeFileSync(dst,out,{flag:'wx',mode:0o600});console.log(hash(out));}
