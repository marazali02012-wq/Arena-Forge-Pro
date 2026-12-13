const {Client}=require('pg'),http=require('node:http'),fs=require('node:fs'),{once}=require('node:events'),{WebSocket}=require('ws');
const {randomUUID,createHash}=require('node:crypto'),assert=require('node:assert/strict');
require('node:test')('two authenticated sockets to native referee to PostgreSQL, client result ignored',{timeout:125000},async t=>{
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 const db=new Client();await db.connect();const q=(s,a)=>db.query(s,a);
 t.after(async()=>{await q('rollback');await db.end()});
 await q('begin');
 if(!(await q("select to_regclass('public.afp_mode_receipts') r")).rows[0].r)for(const file of ['../mode-ledger','finish'])await q(fs.readFileSync(__dirname+'/'+file+'.sql','utf8').replace(/^(BEGIN;|COMMIT;)$/gm,''));
 const users=[randomUUID(),randomUUID()];
 await q("insert into player_profiles(user_id,server_managed,save_data) select u,true,'{}' from unnest($1::uuid[]) u",[users]);
 const deck=JSON.parse(fs.readFileSync(process.env.AFP_DUEL_HTML,'utf8').match(/const AF3411_STARTER_MINION_IDS=(\[.*?\])/)[1]);
 const profile=JSON.stringify({preparedDeckTypes:deck,unlocked:Object.fromEntries(deck.map(k=>[k,true]))});
 const drop=process.env.AFP_DROP_AT_ACK==='1'&&!process.env.AFP_PACKAGE_HTML;
 let settlements=0;const finished=new Map();
 if(process.env.AFP_PAIR_TROPHY==='1')await q('insert into afp_player_trophies(user_id,trophies) select u,100 from unnest($1::uuid[]) u',[users]);
 const auth=http.createServer(async(req,res)=>{
  const user=req.headers.authorization?.split(' ').pop();
  res.setHeader('Content-Type','application/json');
  let data;
  if(req.url==='/auth/v1/user')data={id:user,is_anonymous:false};
  else if(req.url.startsWith('/rest/v1/afp_server_combat_profiles'))data=users.map(user_id=>({user_id,revision:1,profile,source:'server_progression_v1',profile_sha256:createHash('sha256').update(profile).digest('hex')}));
  else if(req.url.startsWith('/rest/v1/player_profiles'))data=users.map(user_id=>({user_id,server_managed:true}));
  else if(req.url.startsWith('/rest/v1/rpc/afp_native_finish')){
   let body='';for await(const chunk of req)body+=chunk;
   const p=JSON.parse(body);
   settlements++;
   if(drop){
    const closed=once(sockets[0],'close');
    sockets[0].close();
    await closed;
   }
   data=(await q('select afp_native_finish($1,$2,$3,$4,$5,$6) n',[p.p_room,p.p_mode,p.p_users,p.p_winner,p.p_stage,p.p_captures])).rows[0].n;
   finished.set(p.p_room,p);
  }else if(req.url.startsWith('/rest/v1/afp_trophy_ledger?')){
   // AFP_PAIR_TROPHY=1: ledger fixture for the client delivery check. The real settlement inside the journal
   // finish is covered by duel/recovery.test.cjs; here the existing trophy authority settles the finished room.
   const room=decodeURIComponent(req.url).match(/match_id=eq\.([0-9a-f-]{36})/)?.[1],p=finished.get(room);
   if(process.env.AFP_PAIR_TROPHY==='1'&&p&&p.p_mode==='arena'&&!(await q('select 1 from afp_trophy_ledger where match_id=$1',[room])).rowCount){
    const w=p.p_winner===2?1:0;
    await q("select afp_trophy_settle($1,$2,$3,$4,clock_timestamp()-interval '60 seconds',clock_timestamp())",[room,p.p_users[w],p.p_users[1-w],p.p_winner===0]);
   }
   data=(await q('select user_id,delta,trophies_after from afp_trophy_ledger where match_id=$1',[room])).rows;
  }else data=[];
  res.end(JSON.stringify(data));
 });
 auth.listen(0,'127.0.0.1');await once(auth,'listening');
 const dir=fs.mkdtempSync('/tmp/afp-duel-'),src=process.env.RENDER_SRC;
 require('../stage-server.cjs')(src,dir+'/server');
 // Accelerate only the isolated host timer. Simulation still uses native 100 ms steps.
 const file=dir+'/server/duel/host.cjs';
 fs.writeFileSync(file,fs.readFileSync(file,'utf8').replace('},100);',process.env.AFP_PAIR_DROP==='1'?'},20);':'},1);'));
 const port=26000+Math.floor(Math.random()*3000);
 const child=require('node:child_process').spawn(process.execPath,[dir+'/server/server.js'],{stdio:['ignore','pipe','inherit'],env:{
  ...process.env,AFP_FOUR_DB:dir+'/four.sqlite',PORT:port,NODE_PATH:src+'/node_modules:'+process.env.NODE_PATH,AFP_LOCAL_QA:'1',CHROMIUM:'/usr/bin/chromium',
  SUPABASE_URL:'http://127.0.0.1:'+auth.address().port,SUPABASE_SECRET_KEY:'local-only',SUPABASE_PUBLISHABLE_KEY:'test'}});
 const sockets=[];
 t.after(()=>{for(const s of sockets)s.terminate();child.kill();auth.close();fs.rmSync(dir,{force:true,recursive:true})});
 await new Promise((resolve,reject)=>{
  const exited=code=>reject(Error('local referee exited before listening: '+code));
  child.once('exit',exited);
  child.stdout.on('data',d=>{
   if(String(d).includes('listening')){child.off('exit',exited);resolve()}
  });
 });
 if(process.env.AFP_PACKAGE_HTML)return require(process.env.AFP_CLIENT_ENGINE==='vm'?'../headless/vm-pair.cjs':'./browser-pair.cjs')(t,port,users,q);
 const results=await Promise.all(users.map(accessToken=>new Promise((resolve,reject)=>{
  const s=new WebSocket('ws://127.0.0.1:'+port+'/ws');sockets.push(s);
  s.on('open',()=>s.send(JSON.stringify({type:'hello',modeId:'arena',partySize:2,nativeDuel:1,accessToken,protocolVersion:1,buildId:'v3.60.26',clientVersionCode:326})));
  s.on('close',()=>drop&&s===sockets[0]&&settlements===1?resolve(null):reject(Error('closed before result')));
  s.on('message',buf=>{
   const m=JSON.parse(buf);
   if(m.type==='server_error')reject(Error(m.code));
   if(m.type==='match_found')s.send(JSON.stringify({type:'battle_result',winnerSeat:9}));
   if(m.type==='battle_state'&&m.revision%10===1)s.send(JSON.stringify({matchId:m.matchId,type:'play',seq:m.lastSeq+1,cardId:m.state.own.hand[Math.floor(m.revision/10)%4],lane:1,x:.35}));
   if(m.type==='battle_result')resolve(m);
  });
 })));
 assert.equal(settlements,1);
 if(drop)assert.equal(results[0],null);
 else assert.deepEqual(results[0].result,results[1].result);
 assert([0,1,2].includes(results[1].result.winnerSeat));
 assert(results.filter(Boolean).every(m=>m.lastSeq>0));
 assert.equal((await q('select * from afp_mode_receipts where room=$1',[results[1].matchId])).rowCount,2);
});
