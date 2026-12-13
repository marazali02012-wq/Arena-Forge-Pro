'use strict';
// Soak for Render Free (512 MiB): staged server.js, headless VM referee, both journals in PostgreSQL
// (AFP_JOURNAL=postgres, AFP_DUEL_JOURNAL=postgres, no disk). One 1v1 and one 4-seat match run at the same
// time, round after round. After every round the test asks a preloaded probe (qa/soak-probe.cjs) for a full GC and the heap,
// so a leak shows as heap growth across rounds. Only timers are accelerated; the simulation keeps 100 ms steps.
// AFP_SOAK_ONLY=duel|four runs one host only (leak bisection). AFP_SOAK_ROUNDS (default 8), AFP_SOAK_TICK_MS (default 10), AFP_SOAK_OVERFLOW=1 adds a second 1v1 pair in round 1.
// AFP_SOAK_DUELS=N starts N 1v1 pairs per round next to the 4-seat match (capacity: AFP_DUEL_MAX); each round reports process CPU.
const {Client}=require('pg'),http=require('node:http'),fs=require('node:fs'),{once}=require('node:events'),{WebSocket}=require('ws');
const {randomUUID,createHash}=require('node:crypto'),assert=require('node:assert/strict'),{test}=require('node:test');
const {spawn}=require('node:child_process');
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const ROUNDS=Number(process.env.AFP_SOAK_ROUNDS||8),DUELS=Number(process.env.AFP_SOAK_DUELS||1),TICK=String(Number(process.env.AFP_SOAK_TICK_MS||10));
const status=(pid,k)=>+fs.readFileSync('/proc/'+pid+'/status','utf8').match(RegExp(k+':\\s+(\\d+)'))[1]/1024;
// Process CPU seconds (user+system) from /proc, for the per-round CPU share.
const HZ=Number(require('node:child_process').execSync('getconf CLK_TCK'))||100;
const cpuSec=pid=>{const f=fs.readFileSync('/proc/'+pid+'/stat','utf8').split(') ')[1].split(' ');return (+f[11]+ +f[12])/HZ};

test('soak: concurrent 1v1 + 4-seat rounds under 512 MiB, one settlement per match, no heap growth',{timeout:3600000},async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 assert.equal(process.env.AFP_REFEREE_ENGINE,'vm');
 const db=new Client();await db.connect();const q=(s,a)=>db.query(s,a);t.after(()=>db.end());
 const has=n=>q('select to_regclass($1) r',[n]).then(r=>!!r.rows[0].r);
 if(!await has('public.afp_mode_receipts'))for(const f of ['../mode-ledger','../duel/finish'])await q(fs.readFileSync(__dirname+'/'+f+'.sql','utf8'));
 if(!await has('public.afp_running_duel'))await q(fs.readFileSync(__dirname+'/../duel/journal.sql','utf8'));
 if(!(await q("select 1 from pg_proc where proname='afp_four_result'")).rowCount)await q(fs.readFileSync(__dirname+'/../kolosus/result.sql','utf8'));
 if(!(await q("select 1 from pg_proc where proname='afp_journal_four'")).rowCount)await q(fs.readFileSync(__dirname+'/../kolosus/pg327.sql','utf8'));
 const deck=JSON.parse(fs.readFileSync(process.env.AFP_DUEL_HTML,'utf8').match(/const AF3411_STARTER_MINION_IDS=(\[.*?\])/)[1]);
 const profile=JSON.stringify({preparedDeckTypes:deck,unlocked:Object.fromEntries(deck.map(k=>[k,true]))});
 const calls={};
 const auth=http.createServer(async(req,res)=>{
  const user=req.headers.authorization?.split(' ').pop(),url=decodeURIComponent(req.url);
  const ids=(url.match(/user_id=in\.\(([^)]*)\)/)?.[1]??'').split(',').map(s=>s.replace(/"/g,'')).filter(Boolean);
  res.setHeader('Content-Type','application/json');
  try{
   let data=[];
   if(url==='/auth/v1/user')data={id:user,is_anonymous:false};
   else if(url.startsWith('/rest/v1/afp_server_combat_profiles'))data=ids.map(user_id=>({user_id,revision:1,profile,source:'server_progression_v1',profile_sha256:createHash('sha256').update(profile).digest('hex')}));
   else if(url.startsWith('/rest/v1/player_profiles'))data=ids.map(user_id=>({user_id,server_managed:true}));
   else if(url.startsWith('/rest/v1/afp_trophy_ledger?')){
    // Trophy receipt read made by host.cjs at every 1v1 settlement; served from the real table when it exists.
    calls.ledger=(calls.ledger||0)+1;const id=url.match(/match_id=eq\.([^&]+)/)?.[1];
    try{data=(await q('select user_id,delta,trophies_after from public.afp_trophy_ledger where match_id=$1',[id])).rows}catch{data=[]}
   }
   else if(url.startsWith('/rest/v1/rpc/')){
    let body='';for await(const c of req)body+=c;
    const name=url.split('/').pop().split('?')[0],args=JSON.parse(body||'{}'),keys=Object.keys(args);
    if(!/^afp_(native_finish|journal_duel|journal_four)$/.test(name))throw Error('unexpected rpc '+name);
    const key=name+(args.p_op?':'+args.p_op:'');calls[key]=(calls[key]||0)+1;
    data=(await q(`select public.${name}(${keys.map((k,i)=>k+'=>$'+(i+1)).join(',')}) a`,keys.map(k=>args[k]))).rows[0].a;
   }
   res.end(JSON.stringify(data));
  }catch(e){res.statusCode=400;res.end(JSON.stringify({message:e.message}))}
 });
 auth.listen(0,'127.0.0.1');await once(auth,'listening');t.after(()=>auth.close());
 const dir=fs.mkdtempSync('/tmp/afp-soak-'),src=process.env.RENDER_SRC;t.after(()=>fs.rmSync(dir,{force:true,recursive:true}));
 require('../stage-server.cjs')(src,dir+'/server');
 const patch=(file,pairs)=>{let s=fs.readFileSync(file,'utf8');for(const [a,b] of pairs){assert.equal(s.split(a).length,2,a);s=s.replace(a,b)}fs.writeFileSync(file,s)};
 patch(dir+'/server/duel/host.cjs',[['},100);','},'+TICK+');']]);
 patch(dir+'/server/kolosus/host.cjs',[['task=setInterval(frame,100)','task=setInterval(frame,'+TICK+')'],['setTimeout(()=>stop(1000),25000)','setTimeout(()=>stop(1000),300)']]);
 const port=27000+Math.floor(Math.random()*2000);
 const child=spawn(process.execPath,['--expose-gc','-r',__dirname+'/soak-probe.cjs',dir+'/server/server.js'],{stdio:['ignore','pipe','pipe'],env:{
  ...process.env,PORT:port,NODE_PATH:src+'/node_modules:'+process.env.NODE_PATH,AFP_LOCAL_QA:'1',AFP_JOURNAL:'postgres',AFP_DUEL_JOURNAL:'postgres',
  AFP_FOUR_MAX:'1',AFP_FOUR_DB:'',SUPABASE_URL:'http://127.0.0.1:'+auth.address().port,SUPABASE_SECRET_KEY:'local-only',SUPABASE_PUBLISHABLE_KEY:'test'}});
 t.after(()=>child.kill('SIGKILL'));
 let log='';child.stderr.on('data',d=>log+=d);
 await new Promise((res,rej)=>{child.once('exit',c=>rej(Error('exit '+c+'\n'+log.slice(-1500))));child.stdout.on('data',d=>{if(String(d).includes('listening'))res()})});
 child.removeAllListeners('exit');
 let probe=null;child.stdout.on('data',d=>{const m=String(d).match(/\[probe\](\{.*\})/);if(m&&probe){probe(JSON.parse(m[1]));probe=null}});
 const heap=()=>new Promise(r=>{probe=r;child.kill('SIGUSR2')});
 let peakRss=0;const sampler=setInterval(()=>{try{peakRss=Math.max(peakRss,status(child.pid,'VmRSS'))}catch{}},100);t.after(()=>clearInterval(sampler));
 // Event-loop delay p95 that the 1v1 CPU guard sees (health endpoint), highest value per round.
 let maxLag=0;const lagger=setInterval(()=>{fetch('http://127.0.0.1:'+port+'/health').then(r=>r.json()).then(h=>{maxLag=Math.max(maxLag,h.duelCapacity?.lagMs??0)}).catch(()=>{})},1000);t.after(()=>clearInterval(lagger));
 const accounts=async k=>{const u=Array.from({length:k},()=>randomUUID());await q("insert into player_profiles(user_id,server_managed,save_data) select x,true,'{}' from unnest($1::uuid[]) x",[u]);return u};
 function client(uid,hello){
  const p={uid,errors:[]},ws=p.ws=new WebSocket('ws://127.0.0.1:'+port+'/ws');
  p.result=new Promise(resolve=>{
   ws.on('error',()=>{});ws.on('close',()=>resolve(null));
   ws.on('open',()=>ws.send(JSON.stringify({protocolVersion:1,buildId:'v3.60.26',clientVersionCode:327,accessToken:uid,...hello})));
   ws.on('message',buf=>{
    const m=JSON.parse(buf);
    if(m.type==='server_error'){p.errors.push(m.code);return}
    if(m.type==='lobby'&&!m.roster.players[m.seat-1].ready)ws.send(JSON.stringify({type:'ready',matchId:m.matchId}));
    if(m.type==='battle_state'&&m.revision%10===1&&m.state?.own?.hand?.length)
     ws.send(JSON.stringify({matchId:m.matchId,type:'play',seq:m.lastSeq+1,cardId:m.state.own.hand[Math.floor(m.revision/10)%m.state.own.hand.length],lane:m.revision%3,x:.35}));
    if(m.type==='battle_result'){p.last=m;resolve(m)}
   });
  });
  return p;
 }
 const settled=room=>q('select count(*)::int n from afp_mode_matches where server_room_id=$1',[room]).then(r=>r.rows[0].n);
 const rounds=[],base=await heap();
 for(let r=1;r<=ROUNDS;r++){
  maxLag=0;
  const t0=Date.now(),cpu0=cpuSec(child.pid),pair=await accounts(2*DUELS),four=await accounts(4);
  const only=process.env.AFP_SOAK_ONLY;
  const duel=only==='four'?[]:pair.map(u=>client(u,{type:'hello',modeId:'arena',partySize:2,nativeDuel:1}));
  const kol=only==='duel'?[]:four.map(u=>client(u,{type:'hello',modeId:'colossus',partySize:4}));
  let overflow=null;
  if(r===1&&process.env.AFP_SOAK_OVERFLOW==='1'){
   await sleep(1500);const [c,d]=await accounts(2);
   overflow=[client(c,{type:'hello',modeId:'arena',partySize:2,nativeDuel:1}),client(d,{type:'hello',modeId:'arena',partySize:2,nativeDuel:1})];
  }
  const [dr,kr]=await Promise.all([Promise.all(duel.map(p=>p.result)),Promise.all(kol.map(p=>p.result))]);
  const dRooms=[...new Set(dr.map(m=>m?.matchId))],kRoom=kr[0]?.matchId;
  assert(dr.every(Boolean),'1v1 round '+r+' ended without a result: '+JSON.stringify(duel.map(p=>p.errors)));
  assert(kr.every(Boolean),'4-seat round '+r+' ended without a result: '+JSON.stringify(kol.map(p=>p.errors)));
  // Every pair has its own match: one shared verdict per room, two seats each.
  for(const id of dRooms){const both=dr.filter(m=>m.matchId===id);assert.equal(both.length,2);assert.deepEqual(both[0].result,both[1].result)}
  if(dr.length)assert.equal(dRooms.length,DUELS);
  assert(kr.every(m=>JSON.stringify(m.result)===JSON.stringify(kr[0].result)));
  // Each match is written once, even with both hosts settling at the same time.
  await sleep(300);
  for(const id of dRooms)assert.equal(await settled(id),1,'1v1 settlement count');
  if(kRoom)assert.equal(await settled(kRoom),1,'4-seat settlement count');
  for(const p of [...duel,...kol])p.ws.close();
  let over=null;
  if(overflow){over=(await Promise.race([Promise.all(overflow.map(p=>p.result)),sleep(20000).then(()=>'timeout')]));
   over={outcome:over==='timeout'?'still waiting':over.every(Boolean)?'played after slot freed':'rejected',errors:overflow.map(p=>p.errors)};overflow.forEach(p=>p.ws.close())}
  await sleep(500);
  const running=(await q('select (select count(*) from afp_running_duel)+(select count(*) from afp_running_four) n').catch(()=>({rows:[{n:'?'}]}))).rows[0].n;
  const wall=(Date.now()-t0)/1000,cpu=+((cpuSec(child.pid)-cpu0)/wall*100).toFixed(1);
  const h=await heap();
  rounds.push({round:r,sec:+wall.toFixed(1),cpuPct:cpu,maxLagMs:maxLag,duels:dRooms.length,duelWinner:dr[0]?.result.winnerSeat,duelRev:dr[0]?.revision,fourWinner:kr[0]?.result.winner??kr[0]?.result,
   running:+running,...h,...(over?{overflow:over}:{})});
  console.log('[soak]',JSON.stringify(rounds.at(-1)));
 }
 const hwm=status(child.pid,'VmHWM');
 // Heap growth per round: least-squares slope over rounds 2..N (round 1 warms caches).
 const pts=rounds.slice(1),mx=pts.reduce((a,x)=>a+x.round,0)/pts.length,my=pts.reduce((a,x)=>a+x.heapMiB,0)/pts.length;
 const slope=pts.reduce((a,x)=>a+(x.round-mx)*(x.heapMiB-my),0)/pts.reduce((a,x)=>a+(x.round-mx)**2,0);
 const summary={rounds:ROUNDS,tickMs:+TICK,baseHeapMiB:base.heapMiB,firstHeapMiB:rounds[0].heapMiB,lastHeapMiB:rounds.at(-1).heapMiB,heapSlopeMiBPerRound:+slope.toFixed(2),
  duelsPerRound:DUELS,cpuPctPerRound:rounds.map(x=>x.cpuPct),peakRssMiB:+peakRss.toFixed(1),vmHwmMiB:+hwm.toFixed(1),rpc:calls};
 console.log('[soak summary]',JSON.stringify(summary));
 assert(hwm<512,'process high-water mark over 512 MiB');
 assert(rounds.every(x=>x.running===0),'a journal row stayed behind');
 if(ROUNDS>=4)assert(slope<1,'heap grows across rounds: '+slope.toFixed(2)+' MiB per round');
});
