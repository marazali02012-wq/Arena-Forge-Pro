const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const {base,changes}=require('./edit.json');
const raw=fs.readFileSync(0),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const mode=process.argv[2], reverse=changes.map(({old,new:n})=>({old:n,new:old}));
if(mode!=='--reverse')a.equal(sha(raw),base);
const replace=(b,list)=>{const spans=list.map(({old,new:n})=>{const o=Buffer.from(old),i=b.indexOf(o); a(i>=0&&i===b.lastIndexOf(o));return [i,o,Buffer.from(n)];}).sort((a,b)=>a[0]-b[0]);
let p=0;const parts=[];for(const [i,o,n] of spans){a(i>=p);parts.push(b.subarray(p,i),n);p=i+o.length;}parts.push(b.subarray(p));return Buffer.concat(parts);};
if(mode==='--reverse'){const original=replace(raw,reverse);a.equal(sha(original),base);a(replace(original,changes).equals(raw));process.stdout.write(original);return;}
const patched=replace(raw,changes),restored=replace(patched,reverse);
a(restored.equals(raw));if(mode==='--emit'){process.stdout.write(patched);return;}console.log(JSON.stringify({base,patched:sha(patched),delta:patched.length-raw.length,rollback:sha(restored)},null,2));
