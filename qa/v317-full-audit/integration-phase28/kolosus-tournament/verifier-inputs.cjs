'use strict';
// Verifier-side read-only input preparation. No engine execution or receipt writer.
const {createHash}=require('node:crypto'),{compile}=require('./bridge-input.audit.cjs');
const hash=x=>createHash('sha256').update(x,'utf8').digest('hex');
const fail=x=>{throw Error(x);};
const obj=x=>x&&typeof x==='object'&&!Array.isArray(x);
const id=x=>typeof x==='string'&&/^[a-z0-9_-]{1,48}$/i.test(x);
const level=x=>Number.isInteger(x)&&x>=1&&x<=30;
function parse(raw,digest,limit){
 if(typeof raw!=='string'||Buffer.byteLength(raw,'utf8')>limit||typeof digest!=='string'||!/^[a-f0-9]{64}$/.test(digest)||hash(raw)!==digest)fail('input_hash_mismatch');
 let data;try{data=JSON.parse(raw);}catch{fail('invalid_input_json');}if(!obj(data))fail('invalid_input_object');return data;
}
function profile(row){
 if(!obj(row)||row.source!=='server_progression_v1'||!Number.isSafeInteger(row.revision)||row.revision<1)fail('invalid_profile_source');
 const p=parse(row.profile,row.profileSha256,200000),deck=p.preparedDeckTypes;
 if(!Array.isArray(deck)||deck.length!==12||!obj(p.unlocked)||!obj(p.heroLevels)||deck.some(t=>!id(t)||!Object.hasOwn(p.unlocked,t)||p.unlocked[t]!==true||!level(p.heroLevels[t]??1)))fail('invalid_profile_deck');
 const hero=p.af332?.sel,heroes=p.af332?.heroes;
 if(!id(hero)||!obj(heroes)||!Object.hasOwn(heroes,hero))fail('invalid_profile_commander');
 const h=heroes[hero];
 if(!obj(h)||h.unlocked!==true||!level(h.lv)||!Array.isArray(h.load)||h.load.length!==2||h.load[0]===h.load[1]||!obj(h.spells)||h.load.some(s=>!id(s)||!Object.hasOwn(h.spells,s)||!level(h.spells[s])))fail('invalid_profile_abilities');
 const rankedProgress=row.rankedProgress;
 if(rankedProgress!==undefined&&(!obj(rankedProgress)||typeof rankedProgress.legacySeeded!=='boolean'||
    !['trophies','wins','losses','draws'].every(k=>Number.isSafeInteger(rankedProgress[k])&&rankedProgress[k]>=0)||
    rankedProgress.trophies>20000))fail('invalid_ranked_progress');
 // The engine must still validate IDs, legal unlocks, gear and deck copy limits against its own catalog.
 return {userId:row.userId,seat:row.seat,revision:row.revision,profileSha256:row.profileSha256,raw:row.profile,
  ...(rankedProgress===undefined?{}:{rankedProgress}),commander:{hero,level:h.lv,abilities:h.load.map(s=>({id:s,level:h.spells[s]})),deck:deck.slice()}};
}
function prepare(bundle,matchId){
 if(!obj(bundle))fail('missing_verifier_inputs');
 const journal=parse(bundle.journalRaw,bundle.journalHash,4000000);
 const snapshot=parse(bundle.profileRaw,bundle.profileHash,1000000);
 const plan=compile({body:journal,journalHash:bundle.journalHash});
 if(plan.matchId!==matchId||snapshot.matchId!==matchId||snapshot.tournamentId!==plan.tournamentId||snapshot.recordId!==plan.recordId||!Array.isArray(snapshot.players)||snapshot.players.length!==2)fail('profile_match_mismatch');
 const players=snapshot.players.map((p,i)=>{if(p?.seat!==i+1||p.userId!==plan.players[i])fail('profile_seat_mismatch');return profile(p);});
 return {scope:'trusted_input_not_verified',engineBuildSha256:'80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d',plan,profileHash:bundle.profileHash,players};
}
async function readInputs(verifierDb,matchId){
 if(typeof matchId!=='string'||!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(matchId))fail('invalid_match_id');
 const r=await verifierDb.rpc('afp_kt_candidate_verifier_inputs',{p_match:matchId});
 if(!r||r.error||!r.data)fail('verifier_inputs_unavailable');
 return prepare(r.data,matchId);
}
module.exports={prepare,readInputs};
