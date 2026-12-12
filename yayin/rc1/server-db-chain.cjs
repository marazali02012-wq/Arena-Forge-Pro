// Release-candidate server DB regression on ONE new disposable cluster (tests share fixtures in this order).
// Astra qa/postgres.cjs order + Kolosus four-seat result + reward grants.
// Harness-only step: reward grants get their own auth.uid() because cloud.test already owns a profile row.
const d=require('node:path').resolve(__dirname,'../../sunucu')+'/';
require(d+'trophy.test.cjs');require(d+'champion/wallet.test.cjs');require(d+'cloud.test.cjs');
require(d+'champion/pipeline.test.cjs');require(d+'kolosus/result.test.cjs');
require('node:test')('harness: fresh auth.uid() for reward grants',async t=>{const {Pool}=require('pg');const db=new Pool();t.after(()=>db.end());
 const u=require('node:crypto').randomUUID();await db.query(`create or replace function auth.uid() returns uuid language sql as $$select '${u}'::uuid$$`);});
require(d+'qa/rewards.test.cjs');
