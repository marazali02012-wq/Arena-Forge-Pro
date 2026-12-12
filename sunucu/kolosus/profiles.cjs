'use strict';
const {createHash}=require('node:crypto');
// Never use player_profiles.save_data or a socket-provided deck for the referee.
async function loadProfiles(admin,users,slots){
 const {data,error}=await admin.from('afp_server_combat_profiles')
   .select('user_id,revision,profile,profile_sha256,source').in('user_id',users);
 if(error||!Array.isArray(data))throw Error('profile_lookup_failed');
 if(!data.length)return null; // Existing equal starter loadouts for unranked rooms.
 if(![2,4].includes(users.length)||data.length!==users.length)throw Error('incomplete_combat_roster');
 return users.map(id=>{
   const row=data.find(r=>r.user_id===id);
   if(!row||row.source!=='server_progression_v1'||!Number.isSafeInteger(row.revision)||row.revision<1||
     typeof row.profile!=='string'||Buffer.byteLength(row.profile)>200000||
     createHash('sha256').update(row.profile).digest('hex')!==row.profile_sha256)throw Error('invalid_combat_snapshot');
   const p=JSON.parse(row.profile);
   if(!Array.isArray(p.preparedDeckTypes)||p.preparedDeckTypes.length!==12||
      p.preparedDeckTypes.some(k=>typeof k!=='string'||!/^[a-z0-9_-]{1,48}$/.test(k)||p.unlocked?.[k]!==true||
       !Number.isInteger(p.heroLevels?.[k]??1)||(p.heroLevels?.[k]??1)<1||(p.heroLevels?.[k]??1)>30))throw Error('invalid_deck');
   checkEquipment(p,slots);
   return p;
 });
}
module.exports={loadProfiles};

// Read the pinned engine's catalog without executing client scripts on Node.
function gearSlots(html){
 const body=html.toString().split('const GEAR_ITEMS={')[1]?.split('};')[0];
 const slots=new Map();
 for(const line of body?.trim().split('\n')||[]){
   const entry=line.match(/^\s*(\w+):\{.*?\bslot:'(\w+)'/);
   if(!entry||slots.has(entry[1]))throw Error('invalid_gear_catalog');
   slots.set(entry[1],entry[2]);
 }
 if(!slots.size)throw Error('missing_gear_catalog');
 return slots;
}
function checkEquipment(p,slots){
 for(const type of new Set(p.preparedDeckTypes)){
   const stage=p.afpMG?.pu?.[type]??0;
   if(!Number.isInteger(stage)||stage<0||stage>5||(p.heroLevels?.[type]===30&&stage))throw Error('invalid_card_stage');
   for(const [slot,id] of Object.entries(p.equippedByHero?.[type]||{})){
     if(id==null)continue;
     if(slots?.get(id)!==slot||!Array.isArray(p.equipmentOwned)||!p.equipmentOwned.includes(id))
       throw Error('invalid_card_gear');
   }
 }
 const hero=p.af332?.sel;
 if(hero==null)return;
 const commander=p.af332.heroes?.[hero],items=p.af332.items;
 if(commander?.unlocked!==true||!Number.isInteger(commander.lv)||commander.lv<1||commander.lv>30)
   throw Error('invalid_commander');
 for(const [slot,id] of Object.entries(commander.gear||{})){
   if(id==null)continue;
   const matches=Array.isArray(items)&&items.filter(i=>i?.id===id);
   const item=matches?.[0];
   if(typeof id!=='string'||!item||matches.length!==1||item.hero!==hero||item.slot!==slot||
      !Number.isInteger(item.lv)||item.lv<1||item.lv>10)throw Error('invalid_commander_gear');
 }
}
module.exports.gearSlots=gearSlots;
