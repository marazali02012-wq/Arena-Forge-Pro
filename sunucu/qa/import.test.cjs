const {Client}=require('pg'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const enroll=require('../rc1/import.cjs');
require('node:test')('signed enrollment and trusted profile publisher share a transaction',async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new Client();await db.connect();t.after(()=>db.end());
 const q=(s,a)=>db.query(s,a);
 assert.equal((await q('select current_database() d')).rows[0].d,'rc1_rehearsal');
 const sql=name=>require('fs').readFileSync(__dirname+'/../../qa/v317-full-audit/integration-phase28/kolosus-tournament/'+name+'.sql','utf8');
 await q('create role afp_kt_progression_writer;'+sql('server-profile.fixture'));
 await q(sql('profile-publisher'));
 const {privateKey,publicKey}=crypto.generateKeyPairSync('ed25519');
 const key=publicKey.export({format:'pem',type:'spki'});
 const uid=crypto.randomUUID(),save={credits:12,level:2,old:true};
 await q('insert into player_profiles(user_id,coins,level,save_data) values($1,12,2,$2)',[uid,save]);
 const combat={preparedDeckTypes:['a'],unlocked:{a:true},heroLevels:{},af332:{}};
 function signed(){
  const payload=JSON.stringify({scope:'test',userId:uid,save,combat,revision:1,combatRevision:0,expires:Date.now()+60000,purpose:'afp_enroll_v1'});
  return {payload,signature:crypto.sign(null,Buffer.from(payload),privateKey).toString('base64')};
 }
 const bad=signed();bad.payload+=' ';
 await assert.rejects(enroll(db,bad,key,'test'),/approval_required/);
 await assert.rejects(enroll(db,signed(),key,'other'),/invalid_approval/);
 await assert.rejects(enroll(db,signed(),key,'test'),/invalid_combat_profile/);
 assert.equal((await q('select server_managed from player_profiles where user_id=$1',[uid])).rows[0].server_managed,false);
 combat.preparedDeckTypes=Array.from({length:12},(_,i)=>'card'+i);
 combat.unlocked=Object.fromEntries(combat.preparedDeckTypes.map(k=>[k,true]));
 const ok=signed();
 for(let i=0;i<2;i++)assert.deepEqual(await enroll(db,ok,key,'test'),{revision:'2',combatRevision:'1'});
});
