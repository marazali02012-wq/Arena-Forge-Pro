'use strict';
// Actual PostgreSQL, actual bracket/pump; synthetic persisted starts and verifier receipts.
// This does not execute the game or the production relay.
const {test}=require('node:test'),a=require('node:assert/strict'),{execFile}=require('node:child_process'),{promisify}=require('node:util'),b=require('./bracket.cjs'),{createStore}=require('./binding.cjs'),{createResultReader,createResultPump}=require('./verified-result-pump.cjs');
const exec=promisify(execFile),q=x=>"'"+String(x).replace(/'/g,"''")+"'",lit=x=>q(JSON.stringify(x))+'::jsonb';
async function sql(s,role='service_role'){const {stdout}=await exec('psql',['-X','-qAt','-v','ON_ERROR_STOP=1','-c','SET ROLE '+role+'; '+s],{timeout:20000});const v=stdout.trim();return v==='t'?true:v==='f'?false:v?JSON.parse(v):null;}
const admin={rpc:async(name,args)=>{try{return{data:await sql('SELECT public.'+name+'('+Object.entries(args).map(([k,v])=>k+' => '+(typeof v==='object'?lit(v):typeof v==='number'?v:q(v))).join(',')+')'),error:null};}catch(e){return{data:null,error:{message:e.stderr||e.message}};}}};
const store=createStore(admin),reader=createResultReader(admin),pump=createResultPump({store,reader});
const uid=i=>'70000000-0000-0000-0000-'+String(i).padStart(12,'0');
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
test('claimed alone, absent row, matched, aborted, wrong mode, missing/future start, or invalid finish cannot advance',async()=>{
 const cases=[null,{status:'matched'},{status:'aborted'},{mode:'arena'},{started:'NULL'},{started:"now()+interval '1 hour'"},{status:'finished'},{status:'finished',finished:"now()-interval '1 hour'"}];
 for(let i=0;i<cases.length;i++){const s=await setup(100+i*10),m=s.matches[0],r=receipt(s,m,m.players[0]);a.equal(await claim(s,m),true);if(cases[i])await record(m,cases[i]);await a.rejects(()=>put(r),/verified_match_not_started/);a.equal(await reader.get(r.resultId),null);a.deepEqual(await store.load(s.id),s);}
});
test('started room requires exactly the assigned two accounts in distinct seats one and two',async()=>{
 const variants=[m=>({players:[m.players[0]]}),m=>({players:[m.players[0],uid(999)]}),m=>({seats:[1,1]}),m=>({seats:[1,3]}),m=>({players:[...m.players,uid(999)],seats:[1,2,3]})];
 for(let i=0;i<variants.length;i++){const s=await setup(300+i*10),m=s.matches[0],r=receipt(s,m,m.players[0]);await claim(s,m);await record(m,variants[i](m));await a.rejects(()=>put(r),/verified_started_roster_mismatch/);a.equal(await reader.get(r.resultId),null);}
});
test('strict start guard preserves waiting, actual persisted final, one champion and immutable retries',async()=>{
 let s=await setup(400);const [m,n]=s.matches,x=receipt(s,m,m.players[0]),y=receipt(s,n,n.players[1]);
 await claim(s,m);await record(m);a.equal(await put(x),true);a.equal(await put(x),false);await pump();s=await store.load(s.id);a.equal(b.view(s,x.winner).status,'waiting');
 await claim(s,n);await record(n,{status:'finished',finished:'now()'});a.equal(await put(y),true);await pump();s=await store.load(s.id);a.equal(s.phase,'final');const f=s.matches.at(-1),z=receipt(s,f,y.winner);a.deepEqual(f.players,[x.winner,y.winner]);await claim(s,f);await a.rejects(()=>put(z),/verified_match_not_started/);await record(f);a.equal(await put(z),true);await pump();const done=await store.load(s.id);a.equal(done.champion,y.winner);a.equal(done.rewardIntent.status,'pending_policy');a.equal(await put(z),false);a.equal((await pump()).applied,0);
});
test('draw replacement requires a fresh persisted start, old receipt cannot be reused',async()=>{
 let s=await setup(500),m=s.matches[0],r=receipt(s,m,null);await claim(s,m);await record(m);a.equal(await put(r),true);await pump();s=await store.load(s.id);const next=s.matches.at(-1),x=receipt(s,next,next.players[0]);a.notEqual(next.id,m.id);await claim(s,next);await a.rejects(()=>put(x),/verified_match_not_started/);await record(next);a.equal(await put(x),true);await pump();a.equal(await put(r),false);
});
test('service role and public clients cannot insert verifier receipts or call internal trigger',async()=>{
 const s=await setup(600),m=s.matches[0],r=receipt(s,m,m.players[0]);await claim(s,m);await record(m);for(const role of ['anon','authenticated','service_role'])await a.rejects(()=>put(r,role),/permission denied/);
 for(const role of ['anon','authenticated','service_role','afp_kt_verifier','afp_kt_recovery'])a.equal(await sql("SELECT has_function_privilege(current_user,'public.afp_kt_candidate_require_started_receipt()','EXECUTE')",role),false);
 a.equal(await put(r),true);
});
