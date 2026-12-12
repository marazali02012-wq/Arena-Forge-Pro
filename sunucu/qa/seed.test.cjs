const assert=require('node:assert/strict'),{Client}=require('pg'),{randomUUID}=require('node:crypto');
require('node:test')('late seed cannot reset earned trophies or credit a settled zero balance',async()=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new Client();await db.connect();
 try{
   await db.query('begin');
   const sql=require('fs').readFileSync(__dirname+'/../01_kupa_otorite.sql','utf8');
   await db.query(sql.slice(sql.indexOf('create or replace function public.afp_trophy_seed_me'),sql.indexOf('-- Sıralama tablosu:')));
   const a=randomUUID(),b=randomUUID();
   const settle=(await db.query("select afp_trophy_settle($1,$2,$3,false,now()-interval '90 seconds',now()) r",[randomUUID(),a,b])).rows[0].r;
   assert.equal(settle.applied,true);
   for(const [user,claim,after] of [[a,0,settle.winner.after],[b,300,settle.loser.after],[randomUUID(),50,50]]){
     await db.query(`create or replace function auth.uid() returns uuid language sql as $$select '${user}'::uuid$$`);
     for(const n of [claim,100]){
       const r=(await db.query('select afp_trophy_seed_me($1) r',[n])).rows[0].r;
       assert.equal(r.seeded,true);assert.equal(r.trophies,after);
     }
   }
 }finally{await db.query('rollback');await db.end()}
});
