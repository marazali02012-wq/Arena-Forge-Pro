'use strict';
// 1v1 return, bot takeover and PostgreSQL restart recovery against the staged server.js,
// a disposable PostgreSQL and the selected referee engine (AFP_REFEREE_ENGINE=vm for the headless one).
const {Client}=require('pg'),http=require('node:http'),fs=require('node:fs'),{once}=require('node:events'),{WebSocket}=require('ws');
const {randomUUID,createHash}=require('node:crypto'),assert=require('node:assert/strict'),{test}=require('node:test');
const {spawn}=require('node:child_process');
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let db,q,deck,profile,settlements=0,authPort,failFinish=false;
test.before(async()=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 db=new Client();await db.connect();q=(s,a)=>db.query(s,a);
 if(!(await q("select to_regclass('public.afp_mode_receipts') r")).rows[0].r)
  for(const file of ['../mode-ledger','finish'])await q(fs.readFileSync(__dirname+'/'+file+'.sql','utf8'));
 if(!(await q("select to_regclass('public.afp_running_duel') r")).rows[0].r)await q(fs.readFileSync(__dirname+'/journal.sql','utf8'));
 deck=JSON.parse(fs.readFileSync(process.env.AFP_DUEL_HTML,'utf8').match(/const AF3411_STARTER_MINION_IDS=(\[.*?\])/)[1]);
 profile=JSON.stringify({preparedDeckTypes:deck,unlocked:Object.fromEntries(deck.map(k=>[k,true]))});
 const auth=http.createServer(async(req,res)=>{
  const user=req.headers.authorization?.split(' ').pop(),url=decodeURIComponent(req.url);
  const ids=(url.match(/user_id=in\.\(([^)]*)\)/)?.[1]??'').split(',').map(s=>s.replace(/"/g,'')).filter(Boolean);
  res.setHeader('Content-Type','application/json');
  let data;
  try{
   if(url==='/auth/v1/user')data={id:user,is_anonymous:false};
   else if(url.startsWith('/rest/v1/afp_server_combat_profiles'))data=ids.map(user_id=>({user_id,revision:1,profile,source:'server_progression_v1',profile_sha256:createHash('sha256').update(profile).digest('hex')}));
   else if(url.startsWith('/rest/v1/player_profiles'))data=ids.map(user_id=>({user_id,server_managed:true}));
   else if(/^\/rest\/v1\/rpc\/(afp_native_finish|afp_journal_duel)$/.test(url)){
    let body='';for await(const chunk of req)body+=chunk;
    const name=url.split('/').pop(),args=JSON.parse(body),keys=Object.keys(args);
    const finish=name==='afp_native_finish'||(name==='afp_journal_duel'&&args.p_op==='finish');
    // Lost settlement: the call never reaches PostgreSQL (crash or network loss on the final step).
    if(finish&&failFinish){res.statusCode=503;res.end(JSON.stringify({message:'lost'}));return}
    if(finish)settlements++;
    data=(await q(`select public.${name}(${keys.map((k,i)=>k+'=>$'+(i+1)).join(',')}) a`,keys.map(k=>args[k]))).rows[0].a;
   }else if(url.startsWith('/rest/v1/afp_trophy_ledger?')){
    const room=url.match(/match_id=eq\.([0-9a-f-]{36})/)?.[1];
    data=(await q('select user_id,delta,trophies_after from afp_trophy_ledger where match_id=$1',[room])).rows;
   }else data=[];
   res.end(JSON.stringify(data));
  }catch(e){res.statusCode=400;res.end(JSON.stringify({message:e.message}))}
 });
 auth.listen(0,'127.0.0.1');await once(auth,'listening');authPort=auth.address().port;auth.unref();
});
test.after(()=>db.end());
async function accounts(n){
 const users=Array.from({length:n},()=>randomUUID());
 await q("insert into player_profiles(user_id,server_managed,save_data) select u,true,'{}' from unnest($1::uuid[]) u",[users]);
 return users;
}
function stageServer(t,{ttl}={}){
 t.after(()=>q('delete from afp_running_duel'));
 const dir=fs.mkdtempSync('/tmp/afp-duel-rec-');
 require('../stage-server.cjs')(process.env.RENDER_SRC,dir+'/server');
 // Isolated timer only: 10 ms per referee step keeps a match a few seconds long.
 const file=dir+'/server/duel/host.cjs';
 fs.writeFileSync(file,fs.readFileSync(file,'utf8').replace('},100);','},10);'));
 // Isolated queue clock only, so a capacity wait longer than the queue timeout fits in a test.
 if(ttl){
  const srv=dir+'/server/server.js',code=fs.readFileSync(srv,'utf8');
  assert(code.includes('const QUEUE_TTL_MS = 60_000;'));
  fs.writeFileSync(srv,code.replace('const QUEUE_TTL_MS = 60_000;','const QUEUE_TTL_MS = '+ttl+';'));
 }
 t.after(()=>fs.rmSync(dir,{force:true,recursive:true}));
 return dir;
}
async function boot(t,dir,env={}){
 const port=26000+Math.floor(Math.random()*3000),src=process.env.RENDER_SRC;
 const child=spawn(process.execPath,[dir+'/server/server.js'],{stdio:['ignore','pipe','pipe'],env:{
  ...process.env,AFP_FOUR_DB:dir+'/four.sqlite',PORT:port,NODE_PATH:src+'/node_modules:'+process.env.NODE_PATH,AFP_LOCAL_QA:'1',
  CHROMIUM:'/usr/bin/chromium',SUPABASE_URL:'http://127.0.0.1:'+authPort,SUPABASE_SECRET_KEY:'local-only',SUPABASE_PUBLISHABLE_KEY:'test',
  AFP_DUEL_GRACE_MS:'2000',...env}});
 child.log='';child.stderr.on('data',d=>child.log+=d);
 t.after(()=>child.kill('SIGKILL'));
 await new Promise((resolve,reject)=>{
  child.once('exit',c=>reject(Error('server exited '+c+'\n'+child.log.slice(-2000))));
  child.stdout.on('data',d=>{if(String(d).includes('listening'))resolve()});
 });
 child.removeAllListeners('exit');
 child.port=port;
 return child;
}
// A scripted 327-style client: plays its first card on every tenth revision.
function player(port,uid,{rejoin,quiet=false,onState,hold}={}){
 const p={uid,states:[],found:[],errors:[],sent:0};
 const ws=p.ws=new WebSocket('ws://127.0.0.1:'+port+'/ws');
 p.result=new Promise((resolve,reject)=>{
  ws.on('error',()=>{});
  ws.on('open',()=>ws.send(JSON.stringify({type:'hello',modeId:'arena',partySize:2,nativeDuel:1,accessToken:uid,protocolVersion:1,
   buildId:'v3.60.26',clientVersionCode:327,...(rejoin?{rejoinMatchId:rejoin}:{})})));
  ws.on('close',()=>resolve(null));
  ws.on('message',buf=>{
   const m=JSON.parse(buf);
   if(m.type==='server_error'){p.errors.push(m.code??m.message??'error');resolve(null)}
   if(m.type==='queue_waiting'){p.waiting=true;if(m.capacityWait)p.capacityWaits=(p.capacityWaits??0)+1}
   if(m.type==='match_found'){p.found.push(m);p.foundAt??=Date.now()}
   if(m.type==='battle_state'){
    p.states.push({revision:m.revision,lastSeq:m.lastSeq,matchId:m.matchId});
    onState?.(m,p);
    if(!quiet&&!hold?.()&&ws.readyState===1&&m.revision%10===1){
     p.sent++;
     ws.send(JSON.stringify({matchId:m.matchId,type:'play',seq:m.lastSeq+1,cardId:m.state.own.hand[Math.floor(m.revision/10)%4],lane:1,x:.35}));
    }
   }
   if(m.type==='battle_result')resolve(m);
  });
 });
 return p;
}
const receipts=room=>q('select account from afp_mode_receipts where room=$1',[room]).then(r=>r.rows.map(x=>x.account).sort());
const running=()=>q('select room,seq,commands from afp_running_duel').then(r=>r.rows);
async function until(fn,ms=60000){const end=Date.now()+ms;while(Date.now()<end){const v=await fn();if(v)return v;await sleep(25)}throw Error('timeout')}
const mem=pid=>+fs.readFileSync('/proc/'+pid+'/status','utf8').match(/VmHWM:\s+(\d+)/)[1]/1024;

test('return before 25 s: the player takes the seat back, one settlement',{timeout:120000},async t=>{
 const s=await boot(t,stageServer(t)),[a,b]=await accounts(2),before=settlements;
 let left=false,back;
 const A=player(s.port,a,{onState:(m,p)=>{if(!left&&m.revision>=40){left=true;p.leftAt={revision:m.revision,lastSeq:m.lastSeq,sent:p.sent};p.ws.close()}}});
 const B=player(s.port,b);
 await until(()=>left);
 assert.equal(await A.result,null);
 await sleep(400);
 back=player(s.port,a,{rejoin:A.found[0].matchId});
 const [ra,rb]=await Promise.all([back.result,B.result]);
 assert.equal(back.found[0].matchId,A.found[0].matchId);
 assert(back.states[0].revision>A.leftAt.revision);
 assert(ra&&rb);assert.deepEqual(ra.result,rb.result);
 // No bot move for the returning seat: its sequence never runs ahead of what the player sent.
 assert(ra.lastSeq<=A.sent+back.sent);
 assert.equal(settlements-before,1);
 assert.deepEqual(await receipts(ra.matchId),[a,b].sort());
 console.log('[return]',{leftAt:A.leftAt,rejoinRevision:back.states[0].revision,final:ra.revision,winner:ra.result.winnerSeat,rssMiB:mem(s.pid)});
});

test('abandon: bot plays after the window, the leaver is still settled',{timeout:120000},async t=>{
 const s=await boot(t,stageServer(t),{AFP_DUEL_JOURNAL:'postgres'}),[a,b]=await accounts(2),before=settlements;
 let left=false,botMoves=0;
 const A=player(s.port,a,{quiet:true,onState:(m,p)=>{if(!left&&m.revision>=5){left=true;p.ws.close()}}});
 const B=player(s.port,b);
 const watch=setInterval(async()=>{
  for(const r of await running())botMoves=Math.max(botMoves,Object.values(r.commands).flat().filter(([seat])=>seat===1).length);
 },100);
 const rb=await B.result;clearInterval(watch);
 assert(rb);
 assert(botMoves>0,'bot never played the empty seat');
 assert.equal(settlements-before,1);
 assert.deepEqual(await receipts(rb.matchId),[a,b].sort());
 assert.equal((await running()).length,0);
 console.log('[abandon]',{botMoves,final:rb.revision,winner:rb.result.winnerSeat,rssMiB:mem(s.pid)});
});

test('intruders and second sessions are refused while a duel runs',{timeout:120000},async t=>{
 const s=await boot(t,stageServer(t)),[a,b,c]=await accounts(3);
 let checked=false;
 const A=player(s.port,a),B=player(s.port,b,{onState:async(m)=>{
  if(checked||m.revision<10)return;checked=true;
  const second=player(s.port,a);await second.result;
  const wrong=player(s.port,a,{rejoin:randomUUID()});await wrong.result;
  const stranger=player(s.port,c,{rejoin:m.matchId});
  await until(()=>stranger.waiting||stranger.errors.length||stranger.found.length,5000);
  stranger.ws.close();
  checked={second:second.errors,wrong:wrong.errors,strangerFound:stranger.found.length};
 }});
 const [ra,rb]=await Promise.all([A.result,B.result]);
 await until(()=>typeof checked==='object');
 assert(ra&&rb);assert.deepEqual(ra.result,rb.result);
 assert.equal(checked.second.length,1);assert.equal(checked.wrong.length,1);assert.equal(checked.strangerFound,0);
 // A repeated settlement call cannot pay twice; a different verdict is refused.
 const facts=await q('select result_json from afp_mode_matches where server_room_id=$1',[ra.matchId]);
 const w=facts.rows[0].result_json.winnerSeat;
 assert.equal((await q('select afp_native_finish($1,$2,$3,$4,$5,$6) n',[ra.matchId,'arena',[a,b],w,[1,1],[0,0]])).rows[0].n,0);
 await assert.rejects(q('select afp_native_finish($1,$2,$3,$4,$5,$6) n',[ra.matchId,'arena',[a,b],w===1?2:1,[1,1],[0,0]]));
 assert.deepEqual(await receipts(ra.matchId),[a,b].sort());
 console.log('[refused]',checked);
});

test('server restart: PostgreSQL replay, both players return, one settlement',{timeout:180000},async t=>{
 const dir=stageServer(t),[a,b]=await accounts(2),before=settlements;
 let s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'}),killedAt=0,matchId,rss;
 const A=player(s.port,a),B=player(s.port,b,{onState:m=>{if(!killedAt&&m.revision>=60){killedAt=m.revision;matchId=m.matchId;rss=mem(s.pid);s.kill('SIGKILL')}}});
 await Promise.all([A.result,B.result]);
 const [row]=await running();
 assert.equal(row.room,matchId);assert(row.seq>=killedAt);
 assert.equal(settlements,before);
 s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'});
 const A2=player(s.port,a,{rejoin:matchId}),B2=player(s.port,b,{rejoin:matchId});
 const [ra,rb]=await Promise.all([A2.result,B2.result]);
 assert(ra&&rb);assert.deepEqual(ra.result,rb.result);
 assert.equal(A2.found[0].matchId,matchId);
 assert(A2.states[0].revision>=row.seq);
 assert.equal(settlements-before,1);
 assert.deepEqual(await receipts(matchId),[a,b].sort());
 assert.equal((await running()).length,0);
 console.log('[restart]',{killedAt,journalSeq:row.seq,resumeRevision:A2.states[0].revision,final:ra.revision,winner:ra.result.winnerSeat,rssBeforeKillMiB:rss,rssAfterMiB:mem(s.pid)});
});

test('restart with nobody returning: bots finish and both accounts are settled',{timeout:180000},async t=>{
 const dir=stageServer(t),[a,b]=await accounts(2),before=settlements;
 let s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'}),matchId;
 const A=player(s.port,a),B=player(s.port,b,{onState:m=>{if(!matchId&&m.revision>=30){matchId=m.matchId;s.kill('SIGKILL')}}});
 await Promise.all([A.result,B.result]);
 s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'});
 const room=await until(async()=>(await q('select 1 from afp_mode_matches where server_room_id=$1',[matchId])).rowCount,120000);
 assert(room);
 assert.equal(settlements-before,1);
 assert.deepEqual(await receipts(matchId),[a,b].sort());
 assert.equal((await running()).length,0);
 // Both accounts are free again.
 const C=player(s.port,a),D=player(s.port,b);
 await until(()=>C.found.length&&D.found.length);
 C.ws.close();D.ws.close();
 console.log('[restart-abandon]',{matchId,rssMiB:mem(s.pid)});
});

test('tampered journal: replay mismatch settles nothing and keeps the journal and both accounts held',{timeout:180000},async t=>{
 const dir=stageServer(t),[a,b]=await accounts(2),before=settlements;
 let s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'}),matchId;
 const A=player(s.port,a),B=player(s.port,b,{onState:m=>{if(!matchId&&m.revision>=30){matchId=m.matchId;s.kill('SIGKILL')}}});
 await Promise.all([A.result,B.result]);
 await q("update afp_running_duel set digest=repeat('0',64)");
 s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'});
 await until(()=>/durable journal retained/.test(s.log),60000);
 // Quarantine: no result, no payment, the evidence row stays for inspection.
 assert.equal((await q('select 1 from afp_mode_matches where server_room_id=$1',[matchId])).rowCount,0);
 assert.equal(settlements,before);
 assert.deepEqual((await running()).map(r=>r.room),[matchId]);
 assert.match(s.log,/recovery cancelled/);
 // Both accounts stay held: a new queue attempt is refused instead of starting a second match.
 const C=player(s.port,a);await C.result;
 assert.equal(C.found.length,0);assert.deepEqual(C.errors,['account_already_in_queue_or_match']);
});

test('final step: a lost settlement keeps the journal, the restart settles it exactly once',{timeout:180000},async t=>{
 const dir=stageServer(t),[a,b]=await accounts(2),before=settlements;
 t.after(()=>{failFinish=false});
 failFinish=true;
 let s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'});
 const A=player(s.port,a),B=player(s.port,b);
 const [ra,rb]=await Promise.all([A.result,B.result]);
 // The verdict was reached but never paid: no result is shown and nothing is settled.
 assert.equal(ra,null);assert.equal(rb,null);
 const [row]=await running(),matchId=row.room;
 assert.equal(settlements,before);
 assert.equal((await q('select 1 from afp_mode_matches where server_room_id=$1',[matchId])).rowCount,0);
 // Both accounts stay held: a new queue attempt is refused instead of starting a second match.
 const held=player(s.port,a);await held.result;
 assert.equal(held.found.length,0);
 s.kill('SIGKILL');
 failFinish=false;
 s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'});
 await until(async()=>(await running()).length===0,60000);
 assert.equal(settlements-before,1);
 assert.deepEqual(await receipts(matchId),[a,b].sort());
 assert.equal((await q('select count(*)::int n from afp_mode_matches where server_room_id=$1',[matchId])).rows[0].n,1);
 // A second restart finds nothing left to settle.
 s.kill('SIGKILL');
 s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres'});
 await sleep(500);
 assert.equal(settlements-before,1);
 const C=player(s.port,a),D=player(s.port,b);
 await until(()=>C.found.length&&D.found.length);
 C.ws.close();D.ws.close();
 console.log('[final-step]',{matchId,journalSeq:row.seq,rssMiB:mem(s.pid)});
});

// Several duels at once: AFP_DUEL_MAX slots, each with its own journal row, referee, reconnect and settlement.
async function queueOne(port,uid,opts){
 const p=player(port,uid,opts);
 await until(()=>p.waiting||p.found.length||p.errors.length,20000);
 return p;
}
// The three running duels are held (their players send no cards, and the leaving seat returns inside the 2 s bot window)
// until the fourth pair has waited longer than the queue clock. Before, the test relied on the duels lasting long enough
// on their own: with the 10 ms test clock a duel lasts a few seconds, seat one left at revision 20 and its bot then
// won quickly, and when referee start-ups are staggered (slow Chromium launches under load) the first duel ended
// before the third started or before the fourth pair queued (2 of 7 Chromium runs).
// AFP_REC_STAGGER_MS (test only) delays each later pair to reproduce that stagger with the VM referee.
test('concurrent 1v1: three duels run together, the fourth pair waits past the queue clock and starts on a free slot',{timeout:240000},async t=>{
 const dir=stageServer(t,{ttl:1500}),users=await accounts(8),before=settlements;
 const s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres',AFP_DUEL_MAX:'3'});
 const stagger=Number(process.env.AFP_REC_STAGGER_MS||0);
 const gate={open:false},hold=()=>!gate.open;
 const ps=[];let back=null;
 for(let i=0;i<6;i++){
  if(stagger&&i&&i%2===0)await sleep(stagger);
  ps.push(await queueOne(s.port,users[i],{hold}));
 }
 await until(()=>ps.every(p=>p.found.length));
 const ids=new Set(ps.map(p=>p.found[0].matchId));
 assert.equal(ids.size,3);
 assert.equal((await running()).length,3,'a held duel ended before all three ran: referee start-ups were further apart than a passive match lasts (VM: ok at 8 s per pair, not at 15 s)');
 const late=[await queueOne(s.port,users[6]),await queueOne(s.port,users[7])];
 assert(late.every(p=>p.waiting&&!p.found.length&&!p.errors.length));
 const waitedFrom=Date.now();
 // Seat one of the first duel leaves once and comes back within the bot window: the other duels never see it.
 ps[0].ws.close();
 assert.equal(await ps[0].result,null);
 back=player(s.port,users[0],{hold,rejoin:ps[0].found[0].matchId});
 await until(()=>back.found.length||back.errors.length,20000);
 // Longer than the 1.5 s queue clock while all three slots stay busy: still queued, refreshed, nobody dropped.
 await until(()=>Date.now()-waitedFrom>2500&&late.every(p=>p.capacityWaits>=1),20000);
 const held=(await running()).length;
 assert.equal(held,3,'a held duel ended on its own');
 assert(late.every(p=>p.waiting&&!p.found.length&&!p.errors.length),'the fourth pair left the queue while every slot was busy');
 const heldRevisions=[back,...ps.slice(1)].map(p=>p.states.at(-1)?.revision);
 gate.open=true;
 const results=await Promise.all([back.result,...ps.slice(1).map(p=>p.result),...late.map(p=>p.result)]);
 assert(results.every(Boolean),'every player gets a result');
 assert.equal(back.found[0].matchId,ps[0].found[0].matchId);
 assert(late.every(p=>p.errors.length===0&&p.found.length===1));
 const lateId=late[0].found[0].matchId;
 assert.equal(late[1].found[0].matchId,lateId);assert(!ids.has(lateId));
 // Started only after more than one queue clock (1.5 s) of capacity wait, with the wait refreshed, not expired.
 assert(late[0].foundAt-waitedFrom>1500,'capacity wait shorter than the queue clock: '+(late[0].foundAt-waitedFrom));
 assert.equal(settlements-before,4);
 for(const id of [...ids,lateId])assert.equal((await receipts(id)).length,2);
 assert.equal((await running()).length,0);
 console.log('[concurrent]',{matches:[...ids,lateId].length,stagger,heldRevisions,waitedMs:late[0].foundAt-waitedFrom,capacityWaits:late.map(p=>p.capacityWaits),maxRss:mem(s.pid)});
});

test('server restart with two duels journaled: both are replayed and each is settled exactly once; a new pair waits for a restored slot',{timeout:240000},async t=>{
 const dir=stageServer(t),users=await accounts(6),before=settlements;
 let s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres',AFP_DUEL_MAX:'2'}),killed=false;
 const ps=[];
 for(let i=0;i<4;i++)ps.push(await queueOne(s.port,users[i],i===3?{onState:m=>{if(!killed&&m.revision>=40){killed=true;s.kill('SIGKILL')}}}:{}));
 await Promise.all(ps.map(p=>p.result));
 const rows=await running();
 assert.equal(rows.length,2);
 assert.equal(settlements,before);
 s=await boot(t,dir,{AFP_DUEL_JOURNAL:'postgres',AFP_DUEL_MAX:'2'});
 // Both slots are held by restored duels: a new pair is queued, not dropped, and starts when one of them settles.
 const fresh=[await queueOne(s.port,users[4]),await queueOne(s.port,users[5])];
 assert(fresh.every(p=>p.waiting&&!p.found.length&&!p.errors.length));
 // One pair returns, the other is finished by bots.
 const first=rows.find(r=>r.room===ps[0].found[0].matchId).room;
 const back=[player(s.port,users[0],{rejoin:first}),player(s.port,users[1],{rejoin:first})];
 const [ra,rb]=await Promise.all(back.map(p=>p.result));
 assert(ra&&rb);assert.deepEqual(ra.result,rb.result);
 const fr=await Promise.all(fresh.map(p=>p.result));
 assert(fr.every(Boolean)&&fresh.every(p=>p.errors.length===0&&p.found.length===1),'the queued pair plays after a restored duel ends');
 assert.equal(fresh[0].found[0].matchId,fresh[1].found[0].matchId);
 assert(!rows.some(r=>r.room===fresh[0].found[0].matchId));
 await until(async()=>(await running()).length===0,120000);
 assert.equal(settlements-before,3);
 for(const r of rows)assert.equal((await q('select count(*)::int n from afp_mode_matches where server_room_id=$1',[r.room])).rows[0].n,1);
 console.log('[restart-two]',{rooms:rows.map(r=>r.seq),queuedPair:fresh[0].found[0].matchId,rssMiB:mem(s.pid)});
});

test('journal: an account can be in one running duel only, and the table holds 64 rows at most',async t=>{
 t.after(()=>q('delete from afp_running_duel'));
 const [a,b,c]=await accounts(3),pin='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b:vm-sim:rng2';
 const setup=users=>JSON.stringify({mode:'arena',seed:1,users,profiles:[{},{}],stage:[1,1]});
 const open=(room,users)=>q('select afp_journal_duel($1,$2,$3,$4,$5) a',['open',room,0,setup(users),pin]);
 assert.equal((await open(randomUUID(),[a,b])).rows[0].a,0);
 await assert.rejects(open(randomUUID(),[b,c]),/account_busy/);
 const more=await accounts(126);
 for(let i=0;i<126;i+=2)await open(randomUUID(),[more[i],more[i+1]]);
 assert.equal((await running()).length,64);
 const [x,y]=await accounts(2);
 await assert.rejects(open(randomUUID(),[x,y]),/journal_full/);
});

test('CPU guard: while the event loop runs late, a new pair waits even below AFP_DUEL_MAX and starts after the running duel',{timeout:180000},async t=>{
 // AFP_DUEL_LAG_MS=0 (isolated QA only) marks any measured delay as overload, so the guard is exercised without starving the CPU.
 const s=await boot(t,stageServer(t),{AFP_DUEL_JOURNAL:'postgres',AFP_DUEL_MAX:'3',AFP_DUEL_LAG_MS:'0'}),users=await accounts(4),before=settlements;
 await sleep(5500);
 const first=[await queueOne(s.port,users[0],{quiet:true}),await queueOne(s.port,users[1],{quiet:true})];
 await until(()=>first.every(p=>p.found.length));
 const next=[await queueOne(s.port,users[2]),await queueOne(s.port,users[3])];
 assert(next.every(p=>p.waiting&&!p.found.length&&!p.errors.length),'second pair must queue while the loop is late');
 assert.equal((await running()).length,1);
 const r=await Promise.all([...first,...next].map(p=>p.result));
 assert(r.every(Boolean));
 assert(next[0].foundAt>=first[0].foundAt);
 assert.equal(next[0].found[0].matchId,next[1].found[0].matchId);
 assert.notEqual(next[0].found[0].matchId,first[0].found[0].matchId);
 assert.equal(settlements-before,2);
 console.log('[cpu-guard]',{firstMs:Date.now()-first[0].foundAt});
});

// Needs the trophy settlement inside the journal finish (QA candidate qa/rc15-rank-payout/rank-multi-patch.cjs,
// path in AFP_RANK_PATCH). The test swaps it into this disposable database only and puts journal.sql back after.
// Claude: journal.sql already carries ChatGPT 89c2a6e6 (integrated 3ceb8e78), so the test runs on the shipped file;
// AFP_RANK_PATCH still patches an unpatched journal.
const shippedJournal=fs.readFileSync(__dirname+'/journal.sql','utf8'),rankShipped=/public\.afp_trophy_settle\(/.test(shippedJournal);
test('arena trophies: each seat receives its own ledger receipt in battle_result, once',{timeout:180000,skip:!process.env.AFP_RANK_PATCH&&!rankShipped},async t=>{
 const sql=rankShipped?shippedJournal:require(process.env.AFP_RANK_PATCH).patch(shippedJournal);
 const swap=async text=>{await q('BEGIN; DROP FUNCTION public.afp_journal_duel(text,uuid,integer,text,text); DROP TABLE public.afp_running_duel; COMMIT;');await q(text)};
 await q('delete from afp_running_duel');await swap(sql);
 const min=(await q("select value from afp_trophy_config where key='min_duration_s'")).rows[0].value;
 // A test match lasts a few seconds of wall time; the 45 s floor is the production value and is put back after.
 await q("update afp_trophy_config set value=1 where key='min_duration_s'");
 t.after(async()=>{await q("update afp_trophy_config set value=$1 where key='min_duration_s'",[min]);await q('delete from afp_running_duel');await swap(fs.readFileSync(__dirname+'/journal.sql','utf8'))});
 const s=await boot(t,stageServer(t),{AFP_DUEL_JOURNAL:'postgres'}),[a,b]=await accounts(2);
 await q('insert into afp_player_trophies(user_id,trophies) select u,100 from unnest($1::uuid[]) u',[[a,b]]);
 const [ra,rb]=await Promise.all([player(s.port,a).result,player(s.port,b).result]);
 assert(ra&&rb);assert.deepEqual(ra.result,rb.result);
 const room=ra.matchId,w=ra.result.winnerSeat;
 const ledger=(await q('select user_id,outcome,delta,trophies_after from afp_trophy_ledger where match_id=$1',[room])).rows;
 assert.equal(ledger.length,2);
 for(const [r,uid] of [[ra,a],[rb,b]]){
  const row=ledger.find(x=>x.user_id===uid);
  assert.deepEqual(r.trophy,{roomId:room,matchId:room,authoritative:true,ok:true,applied:true,duplicate:false,delta:row.delta,after:row.trophies_after});
  if(w)assert.equal(row.outcome,r.seat===w?'win':'loss');
 }
 if(w){const win=w===ra.seat?ra:rb,lose=w===ra.seat?rb:ra;assert.deepEqual([win.trophy.delta,win.trophy.after,lose.trophy.delta,lose.trophy.after],[25,125,-20,80])}
 const balance=(await q('select user_id,trophies from afp_player_trophies where user_id=any($1)',[[a,b]])).rows;
 for(const r of balance)assert.equal(r.trophies,ledger.find(x=>x.user_id===r.user_id).trophies_after);
 assert.deepEqual(await receipts(room),[a,b].sort());
 console.log('[trophy]',{winner:w,ledger:ledger.map(x=>[x.outcome,x.delta,x.trophies_after])});
});
