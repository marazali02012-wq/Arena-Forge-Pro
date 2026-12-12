'use strict';
// Apply the two already-reviewed recipes to the exact RC1.3 package only.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto'),path=require('node:path');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
const blob=b=>crypto.createHash('sha1').update(`blob ${b.length}\0`).update(b).digest('hex');
const [input,output]=process.argv.slice(2);assert.ok(input&&output,'usage: node apply-rc13-account-guards.cjs input.html output.html');
const base=fs.readFileSync(input,'utf8');assert.equal(sha(base),'50bd17e865f7e82f5f4db4e9ad7aded102eb0970fe8a0856c2598ee1a222da96');
const tag='<script id="AFP_LOCAL_ACCOUNT_PROFILES_V360165">';
const script=s=>{assert.equal(s.split(tag).length,2);return s.split(tag)[1].split('</script>')[0]};
assert.equal(sha(script(base)),'f4837f082a9ce1dc24a496b8d4fe8319fea0a6604e65e3a85eeaef0a9d8e7a3e');
const recipes=[['account-slot-guard.cjs','11a6abcc6dc07f13bf89ed14e93c8a44b442cdf3'],['account-rollback.cjs','8c4903b63a2603c292b998b533a7ab52c6527ddb']];
const edits=[];for(const [name,pin] of recipes){const b=fs.readFileSync(path.join(__dirname,name));assert.equal(blob(b),pin);const module={exports:{}};vm.runInNewContext(b.toString('utf8')+'\nmodule.exports.edits=edits;',{require,module});edits.push(...module.exports.edits);}
let out=base;for(const [a,b] of edits){assert.equal(out.split(a).length,2,'nonunique anchor');out=out.replace(a,()=>b);}
let back=out;for(const [a,b] of [...edits].reverse()){assert.equal(back.split(b).length,2,'nonunique inverse');back=back.replace(b,()=>a);}assert.equal(back,base);
new vm.Script(script(out));assert.equal(base.replace(script(base),''),out.replace(script(out),''));assert.equal(sha(out),'f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5');
assert.equal(out.split('v3.60.325').length,3);assert.equal(sha(out.replaceAll('v3.60.325','v3.60.316')),'054266195f8c9fe2c5ddad47a5fb082dc8b0f9be459631a831be7d543dd64b36');
fs.writeFileSync(output,out,{flag:'wx',mode:0o600});console.log(sha(out));
