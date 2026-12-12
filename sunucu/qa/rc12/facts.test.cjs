// Run against the disposable astra-sql-base schema.
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
test('reject malformed native facts before any ledger write in all nine modes',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new(require('pg').Client)();await db.connect();t.after(()=>db.end());
 const q=(s,a)=>db.query(s,a);
 await q('begin');
 try{
  await q(fs.readFileSync(__dirname+'/../../mode-ledger.sql','utf8').replace(/^(BEGIN;|COMMIT;)$/gm,''));
  const uid=require('node:crypto').randomUUID();
  await q("insert into player_profiles(user_id,server_managed,save_data) values($1,true,'{}')",[uid]);
  for(const mode of 'arena colossus boss tower campaign sky flag secret dark'.split(' ')){
   const facts={kind:'native_v1',eligible:true,winnerSeat:1,stage:{1:0},captures:{1:0}};
   if(!['arena','secret','dark','flag'].includes(mode)){
    await q('savepoint roster');
    await q(`with m as (insert into afp_mode_matches(server_room_id,mode_id,build_id,status,verified,result_json)
      values('pair',$1,'rc1','finished',true,$2) returning id)
      insert into afp_mode_match_players(match_id,user_id,seat) select id,gen_random_uuid(),i from m,generate_series(1,2) i`,[mode,facts]);
    await assert.rejects(q("select afp_settle_mode('pair')"),/invalid_native_roster/);
    await q('rollback to roster');
   }
   for(const change of [{winnerSeat:'1'},{stage:{1:'1'}},...(mode==='flag'?[{captures:{1:'2'}}]:[])]){
    await q('savepoint bad');
    await q(`with m as (insert into afp_mode_matches(server_room_id,mode_id,build_id,status,verified,result_json)
      values('bad',$1,'rc1','finished',true,$2) returning id)
      insert into afp_mode_match_players(match_id,user_id,seat) select id,$3,1 from m`,[mode,{...facts,...change},uid]);
    await assert.rejects(q("select afp_settle_mode('bad')"),/invalid_native_roster|missing_mode_facts/);
    await q('rollback to bad');
   }
  }
 }finally{await q('rollback')}
});
