import fs from 'node:fs/promises';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import {PGlite} from '@electric-sql/pglite';
const stock=await fs.readFile(new URL('./stock.sql',import.meta.url));
const gitSha=crypto.createHash('sha1').update('blob '+stock.length+'\0').update(stock).digest('hex');
assert.equal(gitSha,'a766e53cb2e832a9bc0cfce3b3dfc1d200868ff8');
const db=await PGlite.create();
await db.exec(`create role service_role; create role anon; create role authenticated;
create schema auth; create function auth.uid() returns uuid language sql stable as 'select null::uuid';`);
await db.exec(stock.toString());
await db.exec(await fs.readFile(new URL('./settlement.sql',import.meta.url),'utf8'));
import Module,{createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const ids={A:'00000000-0000-0000-0000-00000000000a',B:'00000000-0000-0000-0000-00000000000b'};
for(const id of Object.values(ids)) await db.query('insert into public.afp_player_trophies(user_id,trophies) values ($1::uuid,100)',[id]);
const version=(await db.query('select version() as version')).rows[0].version;
let count=0;
const adapter={createClient:()=>({
 auth:{getUser:async token=>{
  const label=Object.keys(ids).find(x=>x.repeat(36)===token);
  return label?{data:{user:{id:ids[label],email:null}},error:null}:{data:{user:null},error:{message:'Unknown local test account'}};
 }},
 rpc:async (name,a)=>{
  assert.equal(name,'afp_trophy_settle');
  count+=1;
  try{
    const {rows}=await db.transaction(async tx=>{ await tx.exec('set local role service_role'); return await tx.query('select public.afp_trophy_settle($1::text,$2::uuid,$3::uuid,$4::boolean,$5::timestamptz,$6::timestamptz) as data',
      [a.p_match_id,a.p_winner,a.p_loser,a.p_draw,a.p_started_at,a.p_ended_at]); });
    const data=rows[0].data;
    console.log('LOCAL_PG_RPC '+JSON.stringify({count,data}));
    const ledger=(await db.query('select match_id,user_id,outcome,delta,trophies_before,trophies_after from public.afp_trophy_ledger order by outcome')).rows;
    const profiles=(await db.query('select user_id,trophies from public.afp_player_trophies order by user_id')).rows;
    await fs.writeFile(process.env.LOCAL_PG_RESULT,JSON.stringify({gitSha,version,count,params:a,data,ledger,profiles},null,2)+'\n');
    return {data,error:null};
  }catch(e){console.error('LOCAL_PG_FAILURE',e.message);return {data:null,error:{code:e.code,message:e.message}};}
 },
 from:table=>{
  let user;
  const b={
   insert:()=>b,
   select:()=>table==='afp_anticheat_log'?{gte:()=>({order:()=>({limit:async()=>({data:[],error:null})})})}:b,
   update:()=>b,
   eq:(field,value)=>{if(field==='user_id')user=value;return b;},
   single:async()=>({data:{id:'local-match-meta'},error:null}),
   maybeSingle:async()=>{
    assert.equal(table,'afp_player_trophies');
    const q=await db.query('select trophies from public.afp_player_trophies where user_id=$1::uuid',[user]);
    return {data:q.rows[0]??null,error:null};
   },
   then:res=>res({error:null})
  };
  return b;
 }
})};
const orig=Module._load;
Module._load=function(r,...rest){return r==='@supabase/supabase-js'?adapter:orig.call(this,r,...rest);};
require('../candidate.js');
