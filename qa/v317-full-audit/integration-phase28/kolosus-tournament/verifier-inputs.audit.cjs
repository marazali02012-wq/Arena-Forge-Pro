'use strict';
// Actual PostgreSQL, actual bracket/pump; synthetic persisted starts and verifier receipts.
// This does not execute the game or the production relay.
const {test}=require('node:test'),a=require('node:assert/strict'),{execFile}=require('node:child_process'),{promisify}=require('node:util'),b=require('./bracket.cjs'),{createStore}=require('./binding.cjs'),{createResultReader,createResultPump}=require('./verified-result-pump.cjs');
const exec=promisify(execFile),q=x=>"'"+String(x).replace(/'/g,"''")+"'",lit=x=>q(JSON.stringify(x))+'::jsonb';
async function sql(s,role='service_role'){const {stdout}=await exec('psql',['-X','-qAt','-v','ON_ERROR_STOP=1','-c','SET ROLE '+role+'; '+s],{timeout:20000});const v=stdout.trim();return v==='t'?true:v==='f'?false:v?JSON.parse(v):null;}
const admin={rpc:async(name,args)=>{try{return{data:await sql('SELECT public.'+name+'('+Object.entries(args).map(([k,v])=>k+' => '+(typeof v==='object'?lit(v):typeof v==='number'?v:q(v))).join(',')+')'),error:null};}catch(e){return{data:null,error:{message:e.stderr||e.message}};}}};
const store=createStore(admin),reader=createResultReader(admin),pump=createResultPump({store,reader});
const uid=i=>'91000000-0000-0000-0000-'+String(i).padStart(12,'0');
async function setup(offset){let s=b.create();a.equal(await store.create(s),true);for(let i=0;i<4;i++)s=await b.transact(store,s.id,x=>b.join(x,uid(offset+i)));return s;}
const claim=(s,m)=>sql('SELECT public.afp_kt_candidate_claim_room('+q(s.id)+','+q(m.id)+','+lit(m.players)+')');
const receipt=(s,m,w)=>({verified:true,confirmed:true,kind:'server_verified',resultId:'start-guard:'+m.id,matchId:m.id,tournamentId:s.id,players:m.players,outcome:w===null?'draw':'win',winner:w});
const put=(r,role='afp_kt_verifier')=>sql('SELECT public.afp_kt_candidate_verified_put('+lit(r)+')',role);
async function record(m,opt={}){
 const id=await sql('WITH x AS (INSERT INTO public.afp_mode_matches(server_room_id,mode_id,status,build_id,started_at,finished_at) VALUES('+q(m.id)+','+q(opt.mode||'colossus')+','+q(opt.status||'started')+",'qa',"+(opt.started||"now()-interval '10 seconds'")+','+(opt.finished||'NULL')+') RETURNING id) SELECT to_jsonb(id) FROM x','postgres');
 const players=opt.players||m.players,seats=opt.seats||[1,2];
 if(players.length)await sql('INSERT INTO public.afp_mode_match_players(match_id,user_id,seat) VALUES '+players.map((p,i)=>'('+q(id)+','+q(p)+','+(seats[i]||3)+')').join(','),'postgres');
 return id;
}

const capture=(s,m,rid,role='service_role')=>sql('SELECT to_jsonb(public.afp_kt_candidate_capture_profiles('+q(m.id)+','+q(s.id)+','+q(rid)+'))',role);
const read=(m,role='afp_kt_verifier')=>sql('SELECT public.afp_kt_candidate_start_profiles_get('+q(m.id)+')',role);
async function fixture(offset){const s=await setup(offset),m=s.matches[0];await claim(s,m);const rid=await record(m,{status:'matched',started:'NULL'});return {s,m,rid};}
async function profile(id,revision=1,future=false){const p=JSON.stringify({fixture:true,revision,deck:Array(12).fill('qa')});await sql('INSERT INTO public.afp_server_combat_profiles VALUES('+q(id)+','+revision+','+q(p)+',encode(sha256(convert_to('+q(p)+",'UTF8')),'hex'),'server_progression_v1',"+(future?"now()+interval '1 hour'":"now()")+") ON CONFLICT(user_id) DO UPDATE SET revision=excluded.revision,profile=excluded.profile,profile_sha256=excluded.profile_sha256,issued_at=excluded.issued_at",'postgres');}

const {prepare,readInputs}=require('./verifier-inputs.cjs'),{createHash}=require('node:crypto');
const hash=x=>createHash('sha256').update(x,'utf8').digest('hex');
const write=(j)=>sql('SELECT to_jsonb(public.afp_kt_candidate_journal_put('+lit(j)+'))');
const inputs=(m,role='afp_kt_verifier')=>sql('SELECT public.afp_kt_candidate_verifier_inputs('+q(m.id)+')',role);
async function goodProfile(id,lv){
 const data={xp:0,level:1,unlocked:{archer:true},heroLevels:{archer:lv},preparedDeckTypes:Array(12).fill('archer'),af332:{sel:'ruul',heroes:{ruul:{unlocked:true,lv,load:['ru_wave','ru_ash'],spells:{ru_wave:1,ru_ash:2}}}}};
 // Shape fixture only, deliberately not a full legal deck or real profile.
 const p=JSON.stringify(data);await sql('INSERT INTO public.afp_server_combat_profiles VALUES('+q(id)+',1,'+q(p)+','+q(hash(p))+",'server_progression_v1',now())",'postgres');
}
async function pair(offset,withProfiles=true){
 const {s,m,rid}=await fixture(offset);
 if(withProfiles){await goodProfile(m.players[0],2);await goodProfile(m.players[1],7);await capture(s,m,rid);}
 await sql("UPDATE public.afp_mode_matches SET status='started',started_at=now() WHERE id="+q(rid),'postgres');
 const now=Date.now(),j={header:{version:1,mode:'colossus',seed:42,matchId:m.id,tournamentId:s.id,recordId:rid,startAt:now-5000,players:m.players.map((userId,i)=>({seat:i+1,userId,commander:{level:30}}))},actions:[],terminal:{kind:'consensus',reason:'objective',winnerSeat:1,endedAt:now},issues:[],verified:false,scope:'server_observed_peer_relay'};
 const digest=await write(j);return {s,m,r:receipt(s,m,m.players[0]),digest};
}
test('exact DB canonical bytes, two profile revisions, separate verifier reader and hash-bound receipt',async()=>{
 const {m,r,digest}=await pair(500),v=await inputs(m);a.equal(v.journalHash,digest);a.equal(hash(v.journalRaw),v.journalHash);a.equal(hash(v.profileRaw),v.profileHash);
 const db={rpc:async(name,args)=>{a.equal(name,'afp_kt_candidate_verifier_inputs');a.equal(args.p_match,m.id);return {data:await inputs(m)};}};
 const plan=await readInputs(db,m.id);a.deepEqual(plan.players.map(p=>p.commander.level),[2,7]);a.equal(plan.scope,'trusted_input_not_verified');a.ok(!Object.hasOwn(plan,'verified'));a.ok(!Object.hasOwn(plan.plan,'winnerSeat'));
 for(const role of ['anon','authenticated','service_role','afp_kt_recovery'])await a.rejects(()=>inputs(m,role),/permission denied/);
 await a.rejects(()=>put({...r,journalHash:digest}),/trusted_profile_binding_required/);
 await a.rejects(()=>put({...r,journalHash:digest,profileHash:'0'.repeat(64)}),/trusted_profile_binding_required/);
 a.equal(await put({...r,journalHash:digest,profileHash:v.profileHash}),true);
});
test('no snapshot means no bundle and no result',async()=>{const {m,r,digest}=await pair(600,false);a.equal(await inputs(m),null);await a.rejects(()=>put({...r,journalHash:digest,profileHash:'a'.repeat(64)}),/trusted_profile_binding_required/);});
test('raw hash, seat, source, progression and wrong room tampering fail closed',async()=>{
 const {m}=await pair(700),v=await inputs(m);
 for(const key of ['journalRaw','profileRaw'])a.throws(()=>prepare({...v,[key]:v[key]+' '},m.id),/input_hash_mismatch/);
 a.throws(()=>prepare(v,uid(999)),/profile_match_mismatch/);
 const edit=fn=>{const p=JSON.parse(v.profileRaw);fn(p);const raw=JSON.stringify(p);return {...v,profileRaw:raw,profileHash:hash(raw)};};
 for(const fn of [p=>p.players.reverse(),p=>p.players[1].source='client',p=>p.players[1].revision=0,p=>p.players[1].profile+=' ',p=>{const raw=JSON.stringify({preparedDeckTypes:['archer']});p.players[1].profile=raw;p.players[1].profileSha256=hash(raw);}])a.throws(()=>prepare(edit(fn),m.id));
 await a.rejects(()=>readInputs({rpc:async()=>({error:{message:'denied'}})},m.id),/verifier_inputs_unavailable/);
});
