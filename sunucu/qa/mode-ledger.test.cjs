const {Client}=require('pg'),fs=require('node:fs'),assert=require('node:assert/strict');
require('node:test')('compare nine mode receipts to pinned RC1 reward function, replay and wrong role',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const src=fs.readFileSync(process.env.AFP_PACKAGE_HTML,'utf8');
 assert.equal(require('node:crypto').createHash('sha256').update(src).digest('hex'),'40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e');
 const calc=Function('ledger','mode','won','draw','stage',
  src.slice(src.indexOf('const AF_MODE_REWARD_DEFS_V37858='),src.indexOf('let afpModeRewardContextV37858='))+
  'const af36Run={flags:{captures:{ally:2}}},afpEnsureModeRewardLedgerV37858=()=>ledger;'+
  src.slice(src.indexOf('function afpApplyModeSpecificRewardV37858'),src.indexOf('const afpEndGameBeforeModeRewardV37858'))+
  'return afpApplyModeSpecificRewardV37858(mode,won,draw,stage)');
 const c=new Client();await c.connect();t.after(()=>c.end());
 const q=(s,a)=>c.query(s,a);await q('begin');
 try{
  await q(fs.readFileSync(__dirname+'/../mode-ledger.sql','utf8').replace(/^(BEGIN;|COMMIT;)$/gm,''));
  await q(`create or replace function auth.uid() returns uuid language sql as $$select '11111111-1111-1111-1111-111111111111'::uuid$$;
    insert into player_profiles(user_id,server_managed,save_data) values(auth.uid(),true,'{}')`);
  const ledger={};
  for(const mode of 'arena colossus boss tower campaign sky flag secret dark'.split(' ')){
   ledger[mode]={wins:0,streak:0,losses:0,draws:0,best:0,tokens:0,history:[]};
   for(let i=0;i<7;i++){
    const room=mode+i,winner=i===6?0:i===5?2:1;
    const expected=calc(ledger,mode,winner===1,winner===0,10).record;
    await q(`with m as (insert into afp_mode_matches(server_room_id,mode_id,build_id,status,verified,result_json)
     values($1,$2,'rc1','finished',true,$3) returning id)
     insert into afp_mode_match_players(match_id,user_id,seat) select id,auth.uid(),1 from m`,
     [room,mode,{kind:'native_v1',eligible:true,stage:{1:10},captures:{1:2},winnerSeat:winner}]);
    for(const n of [1,0])assert.equal((await q('select afp_settle_mode($1) n',[room])).rows[0].n,n);
    const actual=(await q('select afp_my_mode_receipt($1) r',[room])).rows[0].r.record;
    for(const row of [actual,expected])for(const h of row.history)delete h.at;
    assert.deepEqual(actual,expected);
   }
  }
  await q('set local role authenticated');
  await assert.rejects(q("select afp_settle_mode('arena0')"),/permission denied/);
 }finally{await q('rollback')}
});
