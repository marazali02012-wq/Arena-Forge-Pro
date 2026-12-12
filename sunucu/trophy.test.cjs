// Use a disposable, empty PostgreSQL database only.
const test=require('node:test'),assert=require('node:assert/strict');
const {Pool}=require('pg');
const {readFileSync}=require('node:fs');
test('settlement serializes conflicting accounts and binds the outcome',async t=>{
  const db=new Pool();
 assert.equal(process.env.AFP_DISPOSABLE_DB,"yes","requires a disposable test database");
  t.after(()=>db.end());
  await db.query('create schema auth; create function auth.uid() returns uuid language sql as $$select null::uuid$$; create role authenticated;');
  await db.query(readFileSync(__dirname+'/01_kupa_otorite.sql','utf8'));
  const ids=Array.from({length:4},()=>require('node:crypto').randomUUID());
  const settle=async (i,draw=false,key='match01')=>(await db.query(
    "select afp_trophy_settle($1,$2,$3,$4,now()-interval '60 seconds',now()) as r",
    [key,ids[i],ids[i+1],draw])).rows[0].r;
  const results=await Promise.all(Array.from({length:20},(_,i)=>settle(i%2*2)));
  assert.equal(results.filter(r=>r.applied).length,1);
  assert.equal(results.filter(r=>r.duplicate).length,9);
  assert.equal(results.filter(r=>!r.ok).length,10);
  const winner=results.findIndex(r=>r.applied)%2*2;
  assert.equal((await settle(winner,true)).ok,false);
  for(const key of ['seed:123',' match01','match01 '])assert.equal((await settle(0,false,key)).ok,false);
  assert.equal((await settle(0,null,'match02')).ok,false);
  assert.equal((await db.query('select * from afp_trophy_ledger')).rowCount,2);
  assert.equal((await db.query("select has_function_privilege('authenticated','afp_trophy_settle(text,uuid,uuid,boolean,timestamptz,timestamptz)','execute') allowed")).rows[0].allowed,false);
});
