'use strict';
const {createHash}=require('node:crypto');
// Never use player_profiles.save_data or a socket-provided deck for the referee.
async function loadProfiles(admin,users){
 const {data,error}=await admin.from('afp_server_combat_profiles')
   .select('user_id,revision,profile,profile_sha256,source').in('user_id',users);
 if(error||!Array.isArray(data))throw Error('profile_lookup_failed');
 if(!data.length)return null; // Existing equal starter loadouts for unranked rooms.
 if(data.length!==4)throw Error('incomplete_combat_roster');
 return users.map(id=>{
   const row=data.find(r=>r.user_id===id);
   if(!row||row.source!=='server_progression_v1'||!Number.isSafeInteger(row.revision)||row.revision<1||
     typeof row.profile!=='string'||Buffer.byteLength(row.profile)>200000||
     createHash('sha256').update(row.profile).digest('hex')!==row.profile_sha256)throw Error('invalid_combat_snapshot');
   const p=JSON.parse(row.profile);
   if(!Array.isArray(p.preparedDeckTypes)||p.preparedDeckTypes.length!==12||
      p.preparedDeckTypes.some(k=>typeof k!=='string'||!/^[a-z0-9_-]{1,48}$/.test(k)||p.unlocked?.[k]!==true||
       !Number.isInteger(p.heroLevels?.[k]??1)||(p.heroLevels?.[k]??1)<1||(p.heroLevels?.[k]??1)>30))throw Error('invalid_deck');
   return p;
 });
}
module.exports={loadProfiles};
