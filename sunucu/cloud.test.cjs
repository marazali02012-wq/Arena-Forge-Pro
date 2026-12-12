// Run on the disposable wallet.test.cjs database.
const {Pool}=require('pg'),assert=require('node:assert/strict');
require('node:test')('same-level device race, account switch and wallet revision',async t=>{
 const db=new Pool();t.after(()=>db.end());
 assert.equal(process.env.AFP_DISPOSABLE_DB,"yes","requires a disposable test database");
 const uid=require('node:crypto').randomUUID();
 await db.query(`alter table player_profiles add column nickname text,add column level int,add column created_at timestamptz;
 create or replace function auth.uid() returns uuid language sql as $$select '${uid}'::uuid$$;`);
 await db.query(require('fs').readFileSync(__dirname+'/cloud.sql','utf8'));
 const save=async (rev,deck,user_id=uid)=> (await db.query('select afp_save_profile($1,$2) as rev',
 [{user_id,nickname:'test',coins:10,level:2,save_data:{level:2,credits:10,deck}},rev])).rows[0].rev;
 assert.equal(await save(0,1),'1');
 await assert.rejects(save(0,2),/stale_profile/);
 await assert.rejects(save(1,2,require('node:crypto').randomUUID()),/invalid_profile/);
 const race=await Promise.allSettled([save(1,2),save(1,3)]);
 assert.equal(race.filter(r=>r.value==='2').length,1);
 assert.equal(race.filter(r=>r.reason?.code==='PT409').length,1);
 await db.query("update player_profiles set coins=11,save_data=jsonb_set(save_data,'{credits}','11') where user_id=$1",[uid]);
 await assert.rejects(save(2,4),/stale_profile/);
 assert.equal((await db.query('select coins from player_profiles where user_id=$1',[uid])).rows[0].coins,11);
});
