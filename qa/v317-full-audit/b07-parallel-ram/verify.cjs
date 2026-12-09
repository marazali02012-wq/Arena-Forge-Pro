const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
const match=src.match(/function afCreateAttackBitmapPool\([\s\S]+?(?=\r?\nconst afBatch2DData)/g);
assert.equal(match.length,1);
const create=vm.runInNewContext('('+match[0]+')');
const item=[null,2,3,null,null,'asset'];
function make(){let closes=0;const q=[];const p=create({limit:2000,now:()=>1,decode:()=>new Promise((resolve,reject)=>q.push({resolve,reject}))});return {p,q,bitmap:()=>({width:8,height:12,close(){closes++}}),closes:()=>closes};}
(async()=>{
  {
    const {p,q,bitmap,closes}=make();p.get('x',item);const done=p.wait('x');await Promise.resolve();q[0].resolve(bitmap());await done;
    assert.equal(p.stats().bytes,384);p.releaseReady();p.releaseReady();
    assert.equal(closes(),1);assert.equal(p.stats().bytes,0);assert.equal(p.peek('x'),null);
    console.log('ready retirement/idempotent: PASS');
  }
  {
    const {p,q,bitmap,closes}=make();p.get('x',item);const prior=p.wait('x');await Promise.resolve();p.releaseReady();assert.equal(p.stats().bytes,384);
    p.get('x',item);const fresh=p.wait('x');await Promise.resolve();assert.equal(q.length,2);
    const latest=bitmap();q[1].resolve(latest);await fresh;
    q[0].resolve(bitmap());assert.equal(await prior,null);
    assert.equal(closes(),1);assert.equal(p.stats().bytes,384);assert.equal(p.peek('x'),latest);assert.equal(p.stats().pending,0);
    console.log('late decode/reentry: PASS');
  }
  {
    const {p,q,bitmap}=make();p.get('x',item);const prior=p.wait('x');await Promise.resolve();p.releaseReady();p.get('x',item);const fresh=p.wait('x');await Promise.resolve();
    q[0].reject(new Error('obsolete'));await prior;
    const latest=bitmap();q[1].resolve(latest);await fresh;
    assert.equal(p.peek('x'),latest);assert.equal(p.stats().bytes,384);assert.equal(p.stats().pending,0);
    console.log('late reject/reentry: PASS');
  }
})().catch(e=>{console.error(e);process.exitCode=1});
