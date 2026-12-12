const build=require('../rc1/stage-client.cjs'),assert=require('node:assert/strict');
require('node:test')('stage client refuses production endpoints and removes every production URL',()=>{
 const html=require('fs').readFileSync(process.env.AFP_PACKAGE_HTML,'utf8');
 const cfg={AFP_STAGE_REF:'a'.repeat(20),AFP_STAGE_RENDER:'isolated-fixture.onrender.com',AFP_STAGE_PUBLISHABLE:'sb_publishable_'+'x'.repeat(32)};
 for(const invalid of [{AFP_STAGE_REF:'lvjivtnnclaotayncavj'},{AFP_STAGE_RENDER:'arena-forge-online-server.onrender.com'},{AFP_STAGE_PUBLISHABLE:'sb_secret_invalid'}])
  assert.throws(()=>build(html,{...cfg,...invalid}),/isolated/);
 const out=build(html,cfg);
 assert(!out.includes('lvjivtnnclaotayncavj')&&!out.includes('arena-forge-online-server.onrender.com'));
 assert.equal(out.split(cfg.AFP_STAGE_PUBLISHABLE).length,10);
 assert(out.includes('wss://isolated-fixture.onrender.com/ws'));
});
