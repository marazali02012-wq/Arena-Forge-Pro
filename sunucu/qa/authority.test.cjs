const {Client}=require('pg'),assert=require('node:assert/strict'),fs=require('node:fs');
require('node:test')('managed progression and nine-mode authorization with transactional rollback',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new Client();await db.connect();t.after(()=>db.end());
 const q=(s,a)=>db.query(s,a);
 await q('BEGIN');
 try{
  await q(`create role anon;create role authenticated;create role service_role;
   create schema auth;create function auth.uid() returns uuid language sql as $$select '10000000-0000-0000-0000-000000000001'::uuid$$;
   create table player_profiles(user_id uuid primary key,nickname text,level int,coins int,save_data jsonb,created_at timestamptz);
   create table afp_player_trophies(user_id uuid,trophies int);
   create table afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text,server_room_id text unique,status text,verified boolean,result_json jsonb);
   create table afp_mode_match_players(match_id uuid,user_id uuid,seat smallint);
   insert into player_profiles values(auth.uid(),'old',2,10,'{"level":2,"credits":10,"legacy":42}',now());`);
  for(const file of ['cloud','rewards'])await q(fs.readFileSync(__dirname+'/../'+file+'.sql','utf8').replace(/^(BEGIN;|COMMIT;)$/gm,''));
  const profile=async()=>(await q('select * from player_profiles')).rows[0];
  const old=await profile();assert.equal(old.save_data.legacy,42);assert.equal(old.server_managed,false);
  await q('update player_profiles set server_managed=true');
  const p=await profile();
  async function deny(fn,pattern){
    await q('savepoint reject_request');await assert.rejects(fn(),pattern);await q('rollback to reject_request');
  }
  const save=row=>q('select afp_save_profile($1,$2)',[row,p.save_revision]);
  for(const delta of [{credits:99},{shards:{a:10}},{unlocked:{a:true}},{legacy:undefined},{level:3},{battleChests:[]},{equipmentOwned:['a']},{seasonPass:{}},{trophies:100},{af332:{}}]){
   await deny(()=>save({...p,coins:delta.credits??10,level:delta.level??2,save_data:{...p.save_data,...delta}}),/server_progression_required/);
  }
  await save({...p,save_data:{...p.save_data,settings:{music:true}}});
  for(const mode of ['invalid','unranked','pending','colossus','boss','tower','campaign','arena','sky','secret','flag','dark']){
   await q(`with m as (insert into afp_mode_matches(mode_id,server_room_id,status,verified,result_json)
     values($1,$2,'finished',$3,$4) returning id)
     insert into afp_mode_match_players select id,auth.uid(),1 from m`,
     [['unranked','pending'].includes(mode)?'colossus':mode,mode,mode!=='pending',mode==='unranked'?{kind:'four_seat',ranked:false}:{}]);
   await q(`insert into afp_reward_grants(user_id,source,source_key,items,room_id)
       values(auth.uid(),'mode',$1,'[{"kind":"credits","amount":1}]',$1)`,[mode]);
   const rev=(await profile()).save_revision;
   const claim=()=>q("select afp_claim_grant('mode',$1,$2) r",[mode,rev]);
   if(['invalid','unranked','pending'].includes(mode))await deny(claim,/verified_participation/);
   else{
    assert.equal((await claim()).rows[0].r.applied,true);
    assert.equal((await claim()).rows[0].r.applied,false);
   }
  }
  assert.equal((await profile()).coins,19);
 }finally{await q('ROLLBACK')}
 assert.equal((await q("select to_regclass('public.player_profiles') t")).rows[0].t,null);
});
