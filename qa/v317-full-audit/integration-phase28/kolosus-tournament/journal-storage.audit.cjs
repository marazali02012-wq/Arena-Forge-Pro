'use strict';
// Actual PostgreSQL, actual bracket/pump; synthetic persisted starts and verifier receipts.
// This does not execute the game or the production relay.
const {test}=require('node:test'),a=require('node:assert/strict'),{execFile}=require('node:child_process'),{promisify}=require('node:util'),b=require('./bracket.cjs'),{createStore}=require('./binding.cjs'),{createResultReader,createResultPump}=require('./verified-result-pump.cjs');
const exec=promisify(execFile),q=x=>"'"+String(x).replace(/'/g,"''")+"'",lit=x=>q(JSON.stringify(x))+'::jsonb';
async function sql(s,role='service_role'){const {stdout}=await exec('psql',['-X','-qAt','-v','ON_ERROR_STOP=1','-c','SET ROLE '+role+'; '+s],{timeout:20000});const v=stdout.trim();return v==='t'?true:v==='f'?false:v?JSON.parse(v):null;}
const admin={rpc:async(name,args)=>{try{return{data:await sql('SELECT public.'+name+'('+Object.entries(args).map(([k,v])=>k+' => '+(typeof v==='object'?lit(v):typeof v==='number'?v:q(v))).join(',')+')'),error:null};}catch(e){return{data:null,error:{message:e.stderr||e.message}};}}};
const store=createStore(admin),reader=createResultReader(admin),pump=createResultPump({store,reader});
const uid=i=>'80000000-0000-0000-0000-'+String(i).padStart(12,'0');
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

const save=(j,role='service_role')=>sql('SELECT to_jsonb(public.afp_kt_candidate_journal_put('+lit(j)+'))',role);
const read=(m,role='afp_kt_verifier')=>sql('SELECT public.afp_kt_candidate_journal_get('+q(m.id)+')',role);
async function fixture(offset){const s=await setup(offset),m=s.matches[0];await claim(s,m);const rid=await record(m),now=Date.now();const j={header:{version:1,mode:'colossus',matchId:m.id,tournamentId:s.id,recordId:rid,seed:42,startAt:now-5000,players:m.players.map((userId,i)=>({seat:i+1,userId,commander:{deck:Array(12).fill('card')}}))},actions:m.players.map((userId,i)=>({seq:i+1,seat:i+1,receivedAt:now-4000+i,actionType:'moveCommander',payload:{lane:1,_net:{matchId:m.id,userId,seat:i+1,seq:1}}})),terminal:{endedAt:now,kind:'consensus',reason:'objective',winnerSeat:1},issues:[],verified:false,scope:'server_observed_peer_relay'};return {s,m,j,r:receipt(s,m,m.players[0])};}
test('sealed journal durable idempotent concurrent write, immutable conflict and separate role read',async()=>{
 const {s,m,j,r}=await fixture(100);
 const [a1,a2]=await Promise.all([save(j),save(j)]);a.match(a1,/^[0-9a-f]{64}$/);a.equal(a1,a2);a.deepEqual(await read(m),{body:j,journalHash:a1});
 await a.rejects(()=>save({...j,terminal:{...j.terminal,winnerSeat:2}}),/conflicting_journal/);
 for(const role of ['anon','authenticated','afp_kt_verifier','afp_kt_recovery'])await a.rejects(()=>save(j,role),/permission denied/);
 for(const role of ['anon','authenticated','service_role','afp_kt_recovery'])await a.rejects(()=>read(m,role),/permission denied/);
 await a.rejects(()=>put({...r,journalHash:'0'.repeat(64)}),/complete_journal_required/);
 a.equal(await put({...r,journalHash:a1}),true);await pump();a.equal(b.view(await store.load(s.id),r.winner).status,'waiting');a.equal(await save(j),a1);
});
test('unsealed or mismatched journals rejected without storage or receipt',async()=>{
 const {m,j,r}=await fixture(200);await a.rejects(()=>put(r),/complete_journal_required/);
 for(const edit of [x=>x.verified=true,x=>x.header.recordId=uid(999),x=>x.header.players.reverse(),x=>x.actions[1].seq=3,x=>x.actions[1].payload._net.userId=uid(999),x=>x.actions[1].receivedAt=x.header.startAt-1,x=>x.header.seed=0]){
  const x=structuredClone(j);edit(x);await a.rejects(()=>save(x));}
 a.equal(await read(m),null);
});
test('diagnostic journal remains readable but cannot advance tournament',async()=>{
 const {s,m,j,r}=await fixture(300);j.issues=['missing_client_sequence'];delete j.actions[0].payload._net;
 const hash=await save(j);a.equal((await read(m)).journalHash,hash);await a.rejects(()=>put({...r,journalHash:hash}),/complete_journal_required/);a.deepEqual(await store.load(s.id),s);
});
test('non-objective terminal never qualifies even with valid hash',async()=>{
 const {m,j,r}=await fixture(400);j.terminal.reason='concede';const hash=await save(j);await a.rejects(()=>put({...r,journalHash:hash}),/complete_journal_required/);a.equal((await read(m)).body.terminal.reason,'concede');
});
