const {Client}=require('pg'),assert=require('node:assert/strict'),{randomUUID}=require('node:crypto');
require('node:test')('native finish rolls back both seats, binds roster, rejects conflicting winner',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new Client();await db.connect();t.after(()=>db.end());
 const q=(s,args)=>db.query(s,args);
 await q('BEGIN');
 try{
  for(const file of ['../mode-ledger','finish'])await q(require('fs').readFileSync(__dirname+'/'+file+'.sql','utf8').replace(/^(BEGIN;|COMMIT;)$/gm,''));
  const users=[randomUUID(),randomUUID()].sort(),room=randomUUID();
  await q("insert into player_profiles(user_id,server_managed,save_data) select u,u=$2,'{}' from unnest($1::uuid[]) u",[users,users[0]]);
  const finish=(winner=2,ids=users)=>q("select afp_native_finish($1,'flag',$2,$3,'{0,0}','{0,2}') n",[room,ids,winner]);
  async function deny(fn,re){await q('savepoint deny');await assert.rejects(fn(),re);await q('rollback to deny')}
  await deny(finish,/managed_profile_required/);
  assert.equal((await q('select * from afp_mode_receipts')).rowCount,0);
  await q('update player_profiles set server_managed=true where user_id=$1',[users[1]]);
  await q('set local role service_role');
  for(const n of [2,0])assert.equal((await finish()).rows[0].n,n);
  await deny(()=>finish(1),/conflicting_native/);await deny(()=>finish(2,users.toReversed()),/conflicting_native/);
  await q('reset role');
  assert.deepEqual((await q("select entry->>'tokens' t from afp_mode_receipts order by account")).rows.map(r=>r.t),['0','2']);
  await q('set local role authenticated');await deny(finish,/permission denied/);
 }finally{await q('rollback')}
});
