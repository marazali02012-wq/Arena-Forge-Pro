const {patch,bridge}=require('../rc1/client.cjs'),vm=require('node:vm'),assert=require('node:assert/strict');
require('node:test')('RC1 receipt adapter only imports matching next revision and account',async()=>{
 const html=patch(require('fs').readFileSync(process.env.AFP_PACKAGE_HTML,'utf8'));
 const scripts=[...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].filter(m=>m[1].includes('afpReadMode'));
 assert.equal(scripts.length,2);for(const s of scripts)new vm.Script(s[1]);
 let uid='a',rev=3,stored=0,flip=false;
 const w={},r={mode:'flag',record:{tokens:8},revision:5};
 vm.runInNewContext('('+bridge+')()',{window:w,currentUid:()=>uid,localOwner:()=>uid,localStorage:{getItem:()=>uid},
  lastSeenCloud:()=>({revision:rev}),rememberCloud:(l,c,v)=>rev=v,requireSameUid:x=>assert.equal(x,uid),
  request:async(path,options)=>{assert.equal(options.body,'{"p_room":"r"}');if(flip)uid='b';return r}});
 const read=()=>w.afpReadMode('r','flag',value=>{stored++;return value.tokens===8});
 assert.equal(await read(),false);r.revision=4;
 assert.equal(await read(),true);assert.equal(await read(),false);
 flip=true;await assert.rejects(read());assert.equal(stored,1);
});
