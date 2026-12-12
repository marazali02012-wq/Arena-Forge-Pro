const {loadProfiles}=require('./profiles.cjs'),assert=require('node:assert/strict');
require('node:test')('order combat exports by seat and fail closed on partial or stale hashes',async()=>{
 const ids=['a','b','c','d'],rows=[];
 const db={from(name){assert.equal(name,'afp_server_combat_profiles');return {select:()=>({in:()=>({data:rows})})}}};
 assert.equal(await loadProfiles(db,ids),null);
 for(const id of ids){
   const deck=Array.from({length:12},(_,i)=>id+i);
   const profile=JSON.stringify({preparedDeckTypes:deck,unlocked:Object.fromEntries(deck.map(x=>[x,true]))});
   rows.unshift({user_id:id,source:'server_progression_v1',revision:1,profile,profile_sha256:require('node:crypto').createHash('sha256').update(profile).digest('hex')});
 }
 assert.equal((await loadProfiles(db,ids))[2].preparedDeckTypes[0],'c0');
 rows[0].profile+=' ';await assert.rejects(loadProfiles(db,ids),/invalid_combat_snapshot/);
 rows.shift();await assert.rejects(loadProfiles(db,ids),/incomplete/);
});
