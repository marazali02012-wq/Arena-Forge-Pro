'use strict';
// Offline integration of six previously reviewed RC1.2 changes. Never deploys.
// Usage: node integrate-rc12.cjs BASE_HTML EXACT_RC_SOURCE NEW_OUTPUT_DIR
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),crypto=require('node:crypto'),assert=require('node:assert/strict'),cp=require('node:child_process');
const [input,source,outArg]=process.argv.slice(2);assert.ok(input&&source&&outArg);
const out=path.resolve(outArg),root=path.resolve(source),overlay=path.join(out,'source-overlay');assert.ok(!fs.existsSync(out),'output must be new');
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
const blob=s=>crypto.createHash('sha1').update(`blob ${s.length}\0`).update(s).digest('hex');
const original='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e',oldRef='cd15ed9371d2beffd7a7f0077c87b099e0590051a244d6e96ac1ba21592d59ea';
const expected='a02d7bb962c263f5c4e71d76149d4f9615b18883c9b6456adbfb0552570f409f',newRef='d3386f1b5a9b4f5a4bfdc6add8174f59eb342e3c45c2c251d24e3613d98ca406',managedHash='5d66431f7245ee5706a2fd40ed39f45e4ae6b9a83a418702c24ae0058011799d';
const targets=[
 ['yayin/rc1/p0-tests.sh','5d869bb9fc489b71e7e19caf04d149f8ab249fa5','rc12-p0-pipefail.patch'],
 ['sunucu/kolosus/receipt.cjs','4d0fc4bcf2a9a96fcde9b0238d578252f7486e2d','rc12-receipt-backlog.patch'],
 ['sunucu/kolosus/host.cjs','9c22ca239cc7259fa53657d9598d9dfb9ff8954b','rc12-rejoin-grace.patch'],
 ['sunucu/rc1/client.cjs','749d724355bb53ce4ff7d57bb646296f48ea69a0','rc12-mode-receipt-retry.patch']
];
const base=fs.readFileSync(input,'utf8');assert.equal(hash(base),original);
const pairs=['cloud-restore-guard.cjs','audit-lifecycle.cjs'].map((name,i)=>{
 const p=path.join(__dirname,name),m={exports:{}};
 assert.equal(hash(require(p).transform(base)),['01bcdecfc1b31b7302e3f53cbcc0522881e973dd8ef6066a5fa234d92189c3df','7ceb811f5030478b1d492f598000191387221e5703b47380fd6f9469d9ddcf09'][i]);
 vm.runInNewContext(fs.readFileSync(p,'utf8')+'\nmodule.exports.edits=edits;', {require,module:m});return m.exports.edits;
});
function apply(s,edits,reverse=false){for(const [a,b] of edits){const [from,to]=reverse?[b,a]:[a,b];assert.equal(s.split(from).length,2);s=s.replace(from,()=>to)}return s;}
const combined=apply(apply(base,pairs[0]),pairs[1]);assert.equal(hash(combined),expected);assert.equal(combined,apply(apply(base,pairs[1]),pairs[0]));assert.equal(apply(apply(combined,pairs[1],true),pairs[0],true),base);
const markers=['<meta name="afp-build" content="v3.60.324" />','<title>Arena Forge Pro v3.60.324</title>'];let ref=combined;for(const marker of markers){assert.equal(ref.split(marker).length,2);ref=ref.replace(marker,marker.replace('324','316'));}assert.equal(hash(ref),newRef);
for(const [f,pin] of targets)assert.equal(blob(fs.readFileSync(path.join(root,f))),pin,f);
fs.mkdirSync(overlay,{recursive:true});
function run(args){cp.execFileSync('git',args,{cwd:overlay,stdio:'pipe'});}
for(const [f,pin,p] of targets){const target=path.join(overlay,f);fs.mkdirSync(path.dirname(target),{recursive:true});fs.copyFileSync(path.join(root,f),target);const patch=path.join(__dirname,p);run(['apply','--check',patch]);run(['apply',patch]);run(['apply','-R','--check',patch]);run(['apply','-R',patch]);assert.equal(blob(fs.readFileSync(target)),pin);run(['apply',patch]);}
const host=path.join(overlay,'sunucu/kolosus/host.cjs');let h=fs.readFileSync(host,'utf8');assert.equal(h.split(oldRef).length,2);fs.writeFileSync(host,h.replace(oldRef,newRef));
const stage=require(path.join(overlay,'sunucu/rc1/client.cjs')).patch(combined);assert.equal(hash(stage),managedHash);
function syntax(s){let n=0,modules=0;for(const m of s.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)){if(/\bsrc\s*=/.test(m[1]))continue;if(/type=["']module["']/i.test(m[1])){modules++;continue}if(/type=["'](?!text\/javascript)[^"']+["']/i.test(m[1]))continue;new vm.Script(m[2],{filename:'inline-'+(++n)});}assert.equal(modules,0);return n;}
for(const [f,s] of [['index.html',combined],['referee.html',ref],['managed-source.html',stage]])fs.writeFileSync(path.join(out,f),s,{flag:'wx',mode:0o600});
const report={status:'QA_ONLY_NOT_RELEASE',baseCommit:'2a8a3767a2113ee4b35483c781817e3f665e5a01',original,combined:expected,referee:newRef,managedSource:managedHash,bytes:Buffer.byteLength(combined),delta:Buffer.byteLength(combined)-Buffer.byteLength(base),bothOrdersEqual:true,exactReverse:true,syntax:{package:syntax(combined),referee:syntax(ref),managed:syntax(stage)},sourceOverlay:Object.fromEntries(targets.map(([f])=>[f,blob(fs.readFileSync(path.join(overlay,f)))])),pendingPins:['sunucu/duel/referee.cjs','sunucu/rc1/prepare.sh','sunucu/rc1/stage-client.cjs','sunucu/rc1/qa-bundle.sh','sunucu/qa/mode-ledger.test.cjs','canonical build and manifest'],android:'not rebuilt'};
fs.writeFileSync(path.join(out,'integration.json'),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report,null,2));
