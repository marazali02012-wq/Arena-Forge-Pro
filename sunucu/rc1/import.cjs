'use strict';
// Operator job. Signed payload comes from an independent reconciliation export,
// never a client upload or an automatic copy of player_profiles.
const crypto=require('node:crypto'),fs=require('node:fs');
async function enroll(db,{payload,signature},key,scope){
 if(!scope||typeof payload!=='string'||Buffer.byteLength(payload)>4000000||
   crypto.createPublicKey(key).asymmetricKeyType!=='ed25519'||
   !crypto.verify(null,Buffer.from(payload),key,Buffer.from(signature,'base64')))throw Error('approval_required');
 const v=JSON.parse(payload);
 if(v.purpose!=='afp_enroll_v1'||v.scope!==scope||!Number.isSafeInteger(v.expires)||v.expires<=Date.now()||
   !Number.isSafeInteger(v.revision)||v.revision<1||!Number.isSafeInteger(v.combatRevision)||v.combatRevision<0||
   !v.combat?.preparedDeckTypes||!v.userId||!v.save)throw Error('invalid_approval');
 const combat=JSON.stringify(v.combat);
 await db.query('BEGIN');
 try{
  const r=await db.query('select public.afp_enroll_verified($1,$2,$3) revision',[v.userId,v.revision,v.save]);
  const c=await db.query('select public.afp_kt_publish_combat_profile($1,$2,$3) revision',[v.userId,v.combatRevision,combat]);
  await db.query('COMMIT');
  return {revision:r.rows[0].revision,combatRevision:c.rows[0].revision};
 }catch(e){await db.query('ROLLBACK');throw e}
}
module.exports=enroll;
if(require.main===module)(async()=>{
 const db=new(require('pg').Client)();
 await db.connect();
 try{console.log(await enroll(db,JSON.parse(fs.readFileSync(process.argv[2],'utf8')),
  fs.readFileSync(process.env.AFP_APPROVAL_PUBLIC_KEY),process.env.AFP_IMPORT_SCOPE))}
 finally{await db.end()}
})().catch(e=>{console.error('enrollment failed',e.code||'approval_or_database_error');process.exitCode=1});
