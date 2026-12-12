const {test}=require('node:test'),assert=require('node:assert/strict');
const verify=require('../rc1/google-sync-qa.cjs');
test('isolated profile creation is create-only and re-login is read-only',async()=>{
 let rows=[],writes=0;
 async function request(url,options){
  assert.equal(new URL(url).hostname,'skosusebczjuzowgslnn.supabase.co');
  if(!options.method)return Response.json(rows);
  assert(url.endsWith('/rpc/afp_save_profile'));
  const {p_row,p_expected}=JSON.parse(options.body);
  assert.equal(p_expected,0);
  rows=[{...p_row,save_revision:1}];writes++;
  return Response.json(1);
 }
 const first=await verify('a',{},null,request);
 assert(first.created);
 assert.equal((await verify('a',{},first,request)).created,false);
 assert.equal((await verify('a',{},null,request)).created,false);
 await assert.rejects(verify('b',{},first,request));
 rows[0].save_revision++;
 await assert.rejects(verify('a',{},first,request));
 rows=[];
 await assert.rejects(verify('a',{},first,request));
 assert.equal(writes,1);
});
