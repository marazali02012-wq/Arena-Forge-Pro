// Invoked only by restart-grant.sh in an empty disposable cluster.
const assert=require('node:assert/strict'),fs=require('node:fs');
const {Client}=require('pg');
async function run(phase){
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 assert.match(process.env.PGHOST,/\/afp-pg\.[a-zA-Z0-9]+$/);
 const file=process.env.PGHOST+'/expected.json';
 const db=new Client();
 await db.connect();
 const one=async sql=>(await db.query(sql)).rows[0];
 try{
  const {boot}=await one("select pg_postmaster_start_time()::text boot");
  const snapshot=()=>one(`select p.user_id,p.coins,p.save_revision,p.save_data,t.trophies,
    g.items,g.claimed_at::text,g.receipt from player_profiles p join afp_player_trophies t using(user_id)
    join afp_reward_grants g using(user_id) where p.user_id=auth.uid() and g.source='road' and g.source_key='100'`);
  if(phase==='seed'){
   await db.query(`create or replace function auth.uid() returns uuid language sql as $$select '11111111-1111-1111-1111-111111111111'::uuid$$;
    insert into player_profiles(user_id,level,coins,save_data,server_managed) values(auth.uid(),1,30,'{"level":1,"credits":30}',true);
    insert into afp_player_trophies(user_id,trophies) values(auth.uid(),100);
    insert into afp_reward_grants(user_id,source,source_key,items) values(auth.uid(),'road','100','[{"kind":"credits","amount":20}]')`);
  }else{
   const expected=JSON.parse(fs.readFileSync(file));
   assert.notEqual(boot,expected.boot);
   const before=await snapshot();
   assert.deepEqual(before,expected.row);
   const {r}=await one("select afp_claim_grant('road','100',1) r");
   assert.equal(r.applied,phase==='claim');
   if(phase==='replay'){
    assert.equal(r.receipt,before.receipt);
    assert.deepEqual(await snapshot(),before);
   }
  }
  const row=await snapshot();
  assert.equal(row.coins,phase==='seed'?30:50);
  assert.equal(row.save_data.credits,row.coins);
  assert.equal(Number(row.trophies),100);
  assert.equal(row.receipt===null,phase==='seed');
  fs.writeFileSync(file,JSON.stringify({boot,row}));
  console.log(phase,boot,row.coins,row.trophies,row.save_revision,Boolean(row.receipt));
 }finally{await db.end()}
}
run(process.argv[2]).catch(e=>{console.error(e);process.exitCode=1});
