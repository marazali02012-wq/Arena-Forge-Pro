'use strict';
const {openDuel,compile}=require('./referee.cjs');
const {gearSlots,loadProfiles}=require('../kolosus/profiles.cjs');
const {randomInt,randomUUID}=require('node:crypto');
// 1v1 drop rule (user decision): a dropped seat may rejoin; after BOT_MS offline the server bot plays it
// until the referee verdict. Both seats offline for ABORT_MS ends the match unsettled.
const BOT_MS=Number(process.env.AFP_DUEL_BOT_MS)||25000,BOT_GAP_MS=Number(process.env.AFP_DUEL_BOT_GAP_MS)||3000,ABORT_MS=Number(process.env.AFP_DUEL_ABORT_MS)||60000;
// AFP_REFEREE_ENGINE=vm runs the packed referee in a Node VM (sunucu/headless); default stays Chromium.
function engine(env){
 if(env.AFP_REFEREE_ENGINE!=='vm')return {html:compile(env.AFP_DUEL_HTML),chromium:()=>require('playwright').chromium};
 const vmh=require('../headless/browser.cjs'),pack=vmh.readPack(env.AFP_DUEL_PACK,'35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b');
 if(pack.mode!=='arena')throw Error('wrong duel pack');
 return {html:vmh.packSource(pack),chromium:()=>vmh.chromium(pack)};
}
function factory(env,admin){
 const ref=engine(env),html=ref.html,slots=gearSlots(html),reserved=new Set(),live=new Map();
 let occupied=false;
 async function start(mode,players){
  if(occupied||players.length!==2||players.some(p=>!p.ws.nativeDuel||p.user.isGuest))throw Error('duel_unavailable');
  const users=players.map(p=>p.user.id),peers=players.map(p=>p.ws);
  if(new Set(users).size!==2)throw Error('duplicate_account');
  occupied=true;users.forEach(u=>reserved.add(u));
  const id=randomUUID(),seed=randomInt(1,2147483647),seq=[0,0],pending=[null,null];
  let browser,game,task,busy=false,closed=false,settling=false,revision=0,lastBot=0;
  const offline=[null,null];
  function stop(){
   if(closed)return;
   closed=true;clearInterval(task);occupied=false;users.forEach(u=>reserved.delete(u));live.delete(id);
   for(const ws of peers)if(ws.readyState===1)ws.close();
   if(browser)void browser.close().catch(()=>{});
  }
  const send=(i,msg)=>{if(peers[i].readyState===1)peers[i].send(JSON.stringify({...msg,matchId:id,seat:i+1}))};
  function bind(i,ws){
   peers[i]=ws;offline[i]=null;
   ws.once('close',()=>{if(settling||closed||peers[i]!==ws)return;if(!game){stop();return}offline[i]=Date.now()});
   ws.duelInput=m=>{
    if(game&&m.type==='play'&&m.matchId===id&&m.seq===seq[i]+1&&!pending[i])pending[i]=m;
   };
  }
  try{
   for(const [i,ws] of peers.entries())bind(i,ws);
   const profiles=await loadProfiles(admin,users,slots);
   if(!profiles)throw Error('trusted_profiles_required');
   const {data,error}=await admin.from('player_profiles').select('user_id,server_managed').in('user_id',users);
   if(error||users.some(uid=>!data?.some(p=>p.user_id===uid&&p.server_managed===true)))throw Error('managed_pair_required');
   if(closed)return;
   browser=await ref.chromium().launch({executablePath:env.CHROMIUM,chromiumSandbox:env.AFP_LOCAL_QA!=='1',args:['--disable-gpu']});
   if(closed){await browser.close();return}
   game=await openDuel(browser,html,{mode,id,seed,profiles});
   if(closed)return;
   for(const i of [0,1])send(i,{type:'match_found',seed,modeId:mode});
   live.set(id,{users,rejoin(i,ws){if(closed||settling)return false;const old=peers[i];bind(i,ws);if(old!==ws&&old.readyState===1)old.close(4001,'replaced');
    send(i,{type:'rejoin_ok',seed,modeId:mode,lastSeq:seq[i],revision});return true}});
   task=setInterval(async()=>{
    if(closed||busy)return;
    busy=true;
    try{
     const now=Date.now();
     if(offline[0]!==null&&offline[1]!==null&&now-Math.max(offline[0],offline[1])>=ABORT_MS){stop();return}
     for(const i of [0,1]){
      const cmd=pending[i];pending[i]=null;
      if(cmd&&await game.play(i+1,cmd))seq[i]++;
     }
     let botted=false;
     for(const i of [0,1])if(offline[i]!==null&&now-offline[i]>=BOT_MS&&now-lastBot>=BOT_GAP_MS){await game.bot(i+1);botted=true}
     if(botted)lastBot=now;
     const {verdict}=await game.step();
     revision++;
     if(closed)return;
     if(verdict){
      // A peer closing after the referee verdict cannot cancel delivery to its partner.
      settling=true;
      const stage=profiles.map((p,i)=>mode==='arena'?Math.max(1,players[i].trophies):
       mode==='secret'?Math.min(3,Math.max(1,(p.af35Secret?.stage??0)+1)):0);
      const {data,error}=await admin.rpc('afp_native_finish',{p_room:id,p_mode:mode,p_users:users,
       p_winner:verdict.winnerSeat,p_stage:stage,p_captures:[verdict.captures[1],verdict.captures[2]]});
      if(error||![0,2].includes(data))throw Error('duel_settlement_failed');
      for(const i of [0,1]){
       const peer=peers[i];
       if(peer.readyState!==1||peer.bufferedAmount>1024*1024)continue;
       try{
        const state=await game.view(i+1);
        if(peer.readyState===1&&peer.bufferedAmount<=1024*1024)
         send(i,{type:'battle_result',revision,lastSeq:seq[i],state,result:verdict});
       }catch{/* A failed per-seat view or send must not hide the other seat's result. */}
      }
      stop();
      return;
     }
     for(const i of [0,1]){
      if(peers[i].readyState!==1)continue;
      if(peers[i].bufferedAmount>1024*1024)throw Error('slow_peer');
      send(i,{type:'battle_state',revision,lastSeq:seq[i],state:await game.view(i+1),result:verdict});
     }
    }catch{stop()}finally{busy=false}
   },100);
  }catch(e){stop();throw e}
 }
 // Rejoin of an authenticated account into its own running seat (caller authenticates).
 function rejoin(ws,userId,matchId){
  const m=live.get(matchId),i=m?m.users.indexOf(userId):-1;
  if(i<0)throw Error('rejoin_not_available');
  if(!m.rejoin(i,ws))throw Error('rejoin_not_available');
 }
 return {start,rejoin,has:id=>reserved.has(id)};
}
module.exports={factory,BOT_MS,ABORT_MS};
