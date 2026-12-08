import fs from 'node:fs/promises';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import {PGlite} from '@electric-sql/pglite';
const stock=await fs.readFile('stock.sql');
const gitSha=crypto.createHash('sha1').update('blob '+stock.length+'\0').update(stock).digest('hex');
assert.equal(gitSha,'a766e53cb2e832a9bc0cfce3b3dfc1d200868ff8');
const db=await PGlite.create();
await db.exec(`create role service_role; create role anon; create role authenticated;
create schema auth; create function auth.uid() returns uuid language sql stable as 'select null::uuid';`);
await db.exec(stock.toString());
await db.exec(await fs.readFile('settlement.sql','utf8'));
const winners=['00000000-0000-0000-0000-00000000000a','00000000-0000-0000-0000-00000000000c'];
const losers=['00000000-0000-0000-0000-00000000000b','00000000-0000-0000-0000-00000000000d'];
for(const id of [...winners,...losers])await db.query('insert into public.afp_player_trophies(user_id,trophies) values ($1::uuid,100)',[id]);
async function settle(id,idx,draw,seconds){
 const t=Date.now(),start=new Date(t-seconds*1000).toISOString(),end=new Date(t).toISOString();
 await db.exec('set role service_role');
 try{return (await db.query('select public.afp_trophy_settle($1::text,$2::uuid,$3::uuid,$4::boolean,$5::timestamptz,$6::timestamptz) as data',[id,winners[idx],losers[idx],draw,start,end])).rows[0].data;}
 finally{await db.exec('reset role')}
}
const win=await settle('arena-normal-local',0,false,180), replay=await settle('arena-normal-local',0,false,180);
const draw=await settle('arena-draw-local',1,true,210),tooShort=await settle('arena-short-local',1,false,44);
assert(win.applied&&win.winner.after===125&&win.loser.after===80);
assert(replay.duplicate&&!replay.applied);
assert(draw.applied&&draw.winner.after===100&&draw.loser.after===100&&draw.loser.delta===0&&draw.winner.delta===0);
assert.equal(tooShort.reason,'sure_gecersiz');
const ledger=(await db.query('select match_id,outcome,delta,trophies_after from public.afp_trophy_ledger order by match_id,outcome')).rows;
assert.equal(ledger.length,4);
const version=(await db.query('select version() as version')).rows[0].version;
console.log(JSON.stringify({gitSha,version,win,replay,draw,tooShort,ledger},null,2));
await db.close();
