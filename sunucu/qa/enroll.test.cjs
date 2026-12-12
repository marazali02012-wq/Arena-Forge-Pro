const {Client}=require('pg'),assert=require('node:assert/strict');
require('node:test')('legacy snapshot is preserved, cancellation stops after payout',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const c=new Client();await c.connect();t.after(()=>c.end());
 const q=(s,a)=>c.query(s,a);
 await q('BEGIN');
 try{
  await q(require('fs').readFileSync(__dirname+'/../enroll.sql','utf8').replace(/^(BEGIN;|COMMIT;)$/gm,''));
  const uid=require('crypto').randomUUID(),data={credits:50,level:3,legacy:{unknown:[1,2,3]}};
  await q('insert into player_profiles(user_id,level,coins,save_data) values($1,3,50,$2)',[uid,data]);
  async function deny(s,a,re){await q('savepoint test');await assert.rejects(q(s,a),re);await q('rollback to test')}
  const enroll='select afp_enroll_verified($1,$2,$3) r',cancel='select afp_cancel_enrollment($1,$2) r';
  await deny(enroll,[uid,1,{...data,credits:5}],/snapshot_changed/);
  await deny(enroll,[uid,2,data],/snapshot_changed/);
  for(let i=0;i<10;i++)assert.equal((await q(enroll,[uid,1,data])).rows[0].r,'2');
  assert.equal((await q(cancel,[uid,2])).rows[0].r,'3');
  assert.equal((await q(enroll,[uid,3,data])).rows[0].r,'4');
  await q("update player_profiles set coins=55,save_data=jsonb_set(save_data,'{credits}','55') where user_id=$1",[uid]);
  await deny(cancel,[uid,5],/unsafe_enrollment_rollback/);
  assert.deepEqual((await q("select snapshot->'save_data' s from afp_enrollment_backup where account=$1",[uid])).rows[0].s,data);
  await q('set local role authenticated');
  await deny(enroll,[uid,3,data],/permission denied/);
  await deny('select * from afp_enrollment_backup',[],/permission denied/);
 }finally{await q('rollback')}
});
