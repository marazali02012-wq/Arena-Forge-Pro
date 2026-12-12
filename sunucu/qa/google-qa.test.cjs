const check=require('../rc1/google-qa.cjs'),assert=require('node:assert/strict');
require('node:test')('reject inactive provider and mismatched identity, validate PKCE and revoke only this session',async()=>{
 const key='sb_publishable_'+'x'.repeat(32),user={id:'qa',app_metadata:{provider:'google'},identities:[{provider:'google'}]};
 let active=false,subject='different',closed=0,challenge;
 async function mock(url,opts){
  if(url.endsWith('settings'))return Response.json({external:{google:active}});
  if(url.includes('grant_type')){
   const v=JSON.parse(opts.body).code_verifier;
   assert.equal(require('node:crypto').createHash('sha256').update(v).digest('base64url'),challenge);
   return Response.json({user,access_token:'test'});
  }
  if(url.endsWith('/user'))return Response.json({...user,id:subject});
  assert(url.endsWith('logout?scope=local'));closed++;return new Response();
 }
 await assert.rejects(check(key,mock),/disabled/);
 active=true;
 for(subject of ['different','qa']){
  const flow=await check(key,mock);challenge=new URL(flow.url).searchParams.get('code_challenge');
  if(subject==='qa')await flow.finish('test');else await assert.rejects(flow.finish('test'),/not verified/);
 }
 assert.equal(closed,2);
});
