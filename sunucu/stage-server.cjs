'use strict';
// Stage an isolated copy of the Render service. Never edit its auto-deploy branch.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
function stage(src,dest){
 let s=fs.readFileSync(path.join(src,'server.js'),'utf8');
 if(crypto.createHash('sha256').update(s).digest('hex')!=='7c1235002d3f86339da5fcf2363f001e6369da692e6c1991f612555c3efd77e1')throw Error('server revision mismatch');
 function before(anchor,code){
   if(s.split(anchor).length!==2)throw Error('anchor '+anchor);
   s=s.replace(anchor,()=>code+'\n'+anchor);
 }
 before('async function handleMessage(ws, message) {',`
const nativeDuel=process.env.AFP_DUEL_HTML||process.env.AFP_DUEL_PACK?require('./duel/host.cjs').factory(process.env,adminClient):null;
let four=null;
async function restoreFour(){
const pg=process.env.AFP_JOURNAL==='postgres'?
 await require('./kolosus/pg327.cjs').postgresJournal(adminClient):null;
if(pg&&(!(process.env.AFP_FOUR_HTML||process.env.AFP_FOUR_PACK)||process.env.AFP_FOUR_DB))throw Error('ambiguous_journal_config');
four = process.env.AFP_FOUR_HTML||process.env.AFP_FOUR_PACK ? require('./kolosus/gateway.cjs').gateway({
 authClient,buildId:BUILD_ID,protocol:PROTOCOL_VERSION,ttl:QUEUE_TTL_MS,
 occupied:id=>nativeDuel?.has(id)||joiningUsers.has(id)||[...waitingQueues.values()].some(q=>q.some(e=>e.user.id===id))||
 [...activeRooms.values()].some(r=>!['finished','aborted'].includes(r.status)&&r.clients.has(id)),
 createMatch:require('./kolosus/host.cjs').factory(process.env,adminClient,pg)
}) : null;
}`);
 before("server.listen(PORT, '0.0.0.0', () => {", 'restoreFour().then(()=>{');
 before('function shutdown() {',"}).catch(()=>{console.error('journal startup failed');process.exit(1)});");
 before("    if (message.type === 'rejoin') { await rejoinRoom",`    if(message.type==='rejoin'&&message.nativeDuel===1){
      if(!nativeDuel)throw Error('native_duel_unavailable');
      if(message.buildId!==BUILD_ID||message.protocolVersion!==PROTOCOL_VERSION)throw Error('client_update_required');
      if(typeof message.accessToken!=='string'||message.accessToken.length>8192||message.accessToken.startsWith('guest:'))throw Error('account_required');
      let auth;try{auth=await authClient.auth.getUser(message.accessToken)}catch{throw Error('auth_unavailable')}
      const u=auth?.data?.user;
      if(auth?.error||!u?.id||u.is_anonymous)throw Error('account_required');
      ws.userId=u.id;
      return nativeDuel.rejoin(ws,u.id,message.matchId);
    }
    if(message.modeId==='colossus'&&message.partySize===4){
      if(!four)throw Error('colossus_unavailable');
      return four.join(ws,message);
    }`);
 before("  const recordId = await persistRoom(modeId, roomId, players);","  if(players[0].ws.nativeDuel)return nativeDuel.start(modeId,players);");
 before("  if (!ws.userId) {","  if(ws.duelInput)return ws.duelInput(message);");
 before('  if (joiningUsers.has(user.id))', `  ws.nativeDuel=hello.nativeDuel===1;
  if(ws.nativeDuel&&(!nativeDuel||user.isGuest||partySize!==2))throw Error('native_duel_unavailable');`);
 s=s.replace("const key = queueKey(modeId, partySize, hello.buildId);","const key = queueKey(modeId, partySize, hello.buildId)+(ws.nativeDuel?':native':'');");
 before('  if (joiningUsers.has(user.id))', "  if(nativeDuel?.has(user.id)||four?.has(user.id))throw Error('account_already_in_queue_or_match');");
 before('      if (Buffer.byteLength(raw) > MAX_MESSAGE_BYTES)',"      if(ws.fourSeat)return;");
 before('      ok: true, service:',"      colossusFourSeat:Boolean(four),colossusCapacity:four?.status(),");
 before('    if (state.final) room.finalSnapshotSeq = clientSeq;',`
    if(state.final){
      const hp=x=>Array.isArray(x)&&x.length===3&&x.every(n=>Number.isFinite(n)&&n>=0);
      if(!hp(state.allyPortalHp)||!hp(state.enemyPortalHp)||!Number.isFinite(state.elapsed))throw Error('invalid_terminal_snapshot');
      room.terminal=state.final;
    }`);
 before("  const r = String(reason || '');",`  const problem=require('./ranked.cjs').checkTerminal(room,winnerSeat,reason);
  if(problem)return problem;`);
 before("  if (error || !data || data.ok !== true) {",`  if(data?.ok===true&&!require('./ranked.cjs').validReceipt(data,winnerId,loserId,isDraw))
    return {ok:false,reason:'invalid_trophy_receipt'};`);
 if(fs.existsSync(dest))throw Error('new directory required');
 fs.mkdirSync(dest);
 for(const f of fs.readdirSync(src))if(/\.(js|cjs|json)$/.test(f)&&f!=='server.js')fs.copyFileSync(path.join(src,f),path.join(dest,f));
 const pkg=JSON.parse(fs.readFileSync(path.join(dest,'package.json')));
 const lock=JSON.parse(fs.readFileSync(path.join(dest,'package-lock.json')));
 const delta=require('./referee-deps.json');
 Object.assign(lock.packages,delta);
 pkg.dependencies.playwright=delta['node_modules/playwright'].version;
 pkg.engines.node='>=22.13.0';
 lock.packages[''].dependencies=pkg.dependencies;
 lock.packages[''].engines=pkg.engines;
 for(const [file,data] of [['package.json',pkg],['package-lock.json',lock]])
   fs.writeFileSync(path.join(dest,file),JSON.stringify(data,null,2)+'\n');
 fs.cpSync(path.join(__dirname,'duel'),path.join(dest,'duel'),{recursive:true});
 fs.copyFileSync(path.join(__dirname,'ranked.cjs'),path.join(dest,'ranked.cjs'));
 fs.cpSync(path.join(__dirname,'kolosus'),path.join(dest,'kolosus'),{recursive:true});
 // VM referee code only. Packs are private build output and are passed by path (AFP_*_PACK).
 fs.cpSync(path.join(__dirname,'headless'),path.join(dest,'headless'),{recursive:true,filter:f=>!/\.engine\.json$|private-engine|\.test\.cjs$|probe-vm|pack\.cjs$/.test(f)});
 fs.writeFileSync(path.join(dest,'server.js'),s);
}
module.exports=stage;
if(require.main===module)stage(process.argv[2],process.argv[3]);
