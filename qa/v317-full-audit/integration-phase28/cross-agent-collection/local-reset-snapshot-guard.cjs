'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
const BASE='0ad5a012340788e7b766d1abe303f17fa4175aec6a5de25243224d4cff3eba6d';
// Confirmed local reset must also remove its own rotating recovery candidates.
// No session, cloud owner, remote save or other account's slot is touched.
const edits=[[
 "k==='arenaForgeProLastValidV19'||k==='arenaForgeProfileBackup'||k==='arenaForgeProSettingsV274'",
 "k==='arenaForgeProLastValidV19'||k==='arenaForgeProfileBackup'||k==='arenaForgeProSnapshotsV19'||k==='arenaForgeProSealV1'||k==='arenaForgeProSettingsV274'"
]];
function transform(src){assert.equal(sha(src),BASE);let out=src;for(const [a,b] of edits){assert.equal(out.split(a).length,2);assert.ok(!out.includes(b));out=out.replace(a,()=>b);}let back=out;for(const [a,b] of [...edits].reverse()){assert.equal(back.split(b).length,2);back=back.replace(b,()=>a);}assert.equal(back,src);return out;}
module.exports={transform,edits};
if(require.main===module){const [src,dst]=process.argv.slice(2);assert.ok(src&&dst);const out=transform(fs.readFileSync(src,'utf8'));fs.writeFileSync(dst,out,{flag:'wx',mode:0o600});console.log(sha(out));}
