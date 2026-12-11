'use strict';
// Actual PostgreSQL, actual bracket/pump; synthetic persisted starts and verifier receipts.
// This does not execute the game or the production relay.
const {test}=require('node:test'),a=require('node:assert/strict'),{execFile}=require('node:child_process'),{promisify}=require('node:util'),b=require('./bracket.cjs'),{createStore}=require('./binding.cjs'),{createResultReader,createResultPump}=require('./verified-result-pump.cjs');
const exec=promisify(execFile),q=x=>"'"+String(x).replace(/'/g,"''")+"'",lit=x=>q(JSON.stringify(x))+'::jsonb';
async function sql(s,role='service_role'){const {stdout}=await exec('psql',['-X','-qAt','-v','ON_ERROR_STOP=1','-c','SET ROLE '+role+'; '+s],{timeout:20000});const v=stdout.trim();return v==='t'?true:v==='f'?false:v?JSON.parse(v):null;}
const admin={rpc:async(name,args)=>{try{return{data:await sql('SELECT public.'+name+'('+Object.entries(args).map(([k,v])=>k+' => '+(typeof v==='object'?lit(v):typeof v==='number'?v:q(v))).join(',')+')'),error:null};}catch(e){return{data:null,error:{message:e.stderr||e.message}};}}};
const store=createStore(admin),reader=createResultReader(admin),pump=createResultPump({store,reader});
const uid=i=>'90000000-0000-0000-0000-'+String(i).padStart(12,'0');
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
test('missing authority never falls back to client setup',async()=>{const {s,m,rid}=await fixture(100);await a.rejects(()=>capture(s,m,rid),/trusted_profile_missing/);await profile(m.players[0]);await a.rejects(()=>capture(s,m,rid),/trusted_profile_missing/);a.equal(await read(m),null);await profile(m.players[1]);a.match(await capture(s,m,rid),/^[0-9a-f]{64}$/);});
test('atomic immutable snapshot, concurrent capture and later revision cannot replace it',async()=>{const {s,m,rid}=await fixture(200);for(const p of m.players)await profile(p);const [x,y]=await Promise.all([capture(s,m,rid),capture(s,m,rid)]);a.equal(x,y);const before=await read(m);a.equal(before.snapshotHash,x);a.deepEqual(before.body.players.map(p=>[p.seat,p.userId,p.revision]),m.players.map((p,i)=>[i+1,p,1]));await profile(m.players[0],2);a.equal(await capture(s,m,rid),x);a.deepEqual(await read(m),before);await a.rejects(()=>capture(s,m,uid(999)),/profile_snapshot_conflict/);});
test('no late capture after match start; reject future profile and wrong roster',async()=>{const {s,m,rid}=await fixture(300);await profile(m.players[0],1,true);await profile(m.players[1]);await a.rejects(()=>capture(s,m,rid),/trusted_profile_missing/);await profile(m.players[0]);await sql("UPDATE public.afp_mode_match_players SET seat=1 WHERE match_id="+q(rid),'postgres');await a.rejects(()=>capture(s,m,rid),/profile_wrong_roster/);await sql("UPDATE public.afp_mode_matches SET status='started',started_at=now() WHERE id="+q(rid),'postgres');await a.rejects(()=>capture(s,m,rid),/profile_capture_not_before_start/);});
test('authority writer and verifier reader remain separate',async()=>{const {s,m,rid}=await fixture(400);for(const p of m.players)await profile(p);for(const role of ['anon','authenticated','afp_kt_verifier','afp_kt_recovery'])await a.rejects(()=>capture(s,m,rid,role),/permission denied/);await capture(s,m,rid);for(const role of ['anon','authenticated','service_role','afp_kt_recovery'])await a.rejects(()=>read(m,role),/permission denied/);a.ok(await read(m));});
