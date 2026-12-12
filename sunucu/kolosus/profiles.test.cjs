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
require('node:test')('validate signed equipment against pinned slots and per-hero ownership',async()=>{
 const slots=require('./profiles.cjs').gearSlots("const GEAR_ITEMS={\n blade:{name:'B',slot:'weapon'}\n};");
 const ids=['a','b','c','d'];
 const base={preparedDeckTypes:Array(12).fill('x'),unlocked:{x:true},heroLevels:{x:29},afpMG:{pu:{x:5}},
  equippedByHero:{x:{weapon:'blade'}},equipmentOwned:['blade'],
  af332:{sel:'h',heroes:{h:{unlocked:true,lv:30,gear:{ring:'r'}}},items:[{id:'r',hero:'h',slot:'ring',lv:10}]}};
 function load(p){
   const profile=JSON.stringify(p),profile_sha256=require('node:crypto').createHash('sha256').update(profile).digest('hex');
   const data=ids.map(user_id=>({user_id,profile,profile_sha256,revision:1,source:'server_progression_v1'}));
   return loadProfiles({from:()=>({select:()=>({in:()=>({data})})})},ids,slots);
 }
 assert.equal((await load(base)).length,4);
 for(const change of [p=>p.heroLevels.x=30,p=>p.afpMG.pu.x=-1,p=>p.afpMG.pu.x=6,p=>p.equipmentOwned='blade',
   p=>p.equipmentOwned=[],p=>p.equippedByHero.x={armor:'blade'},p=>p.af332.items[0].hero='z',
   p=>p.af332.items[0].lv=11,p=>p.af332.items.push(p.af332.items[0]),p=>p.af332.heroes.h.unlocked=false]){
   const p=structuredClone(base);change(p);await assert.rejects(load(p),/invalid_/);
 }
});
