'use strict';
const {openDuel,compile}=require('./referee.cjs');
const {gearSlots,loadProfiles}=require('../kolosus/profiles.cjs');
const {randomInt,randomUUID,createHash}=require('node:crypto');
// Same disconnect rule as Kolosus 2v2: after 25 s away a bot plays that seat (one card at most every 3 s),
// a returning player takes the seat back, and the match is always settled by the referee.
const GRACE_MS=25000,BOT_GAP=30; // 30 referee steps = 3 s of match time
// AFP_REFEREE_ENGINE=vm runs the packed referee in a Node VM (sunucu/headless); default stays Chromium.
function engine(env){
 if(env.AFP_REFEREE_ENGINE!=='vm')return {html:compile(env.AFP_DUEL_HTML),chromium:()=>require('playwright').chromium};
 const vmh=require('../headless/browser.cjs'),pack=vmh.readPack(env.AFP_DUEL_PACK,'35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b');
 if(pack.mode!=='arena')throw Error('wrong duel pack');
 return {html:vmh.packSource(pack),chromium:()=>vmh.chromium(pack)};
}
const hashOf=v=>createHash('sha256').update(JSON.stringify(v,(k,x)=>k==='snapshotSeq'?undefined:x)).digest('hex');
const valid=c=>c&&c.type==='play'&&Number.isSafeInteger(c.seq)&&Number.isSafeInteger(c.cardId)&&Number.isInteger(c.lane)&&Number.isFinite(c.x);
function factory(env,admin){
 const ref=engine(env),html=ref.html,slots=gearSlots(html),reserved=new Set();
 // Shorter windows only in isolated local QA.
 const grace=env.AFP_LOCAL_QA==='1'&&env.AFP_DUEL_GRACE_MS?Number(env.AFP_DUEL_GRACE_MS):GRACE_MS;
 let occupied=false,current=null,journal=null,blocked=0;
 function run(setup,sockets,saved){
  const {id,mode,seed,users,profiles,stage}=setup;
  const seq=[0,0],pending=[null,null],peers=[null,null],away=[0,0];
  let browser,game,task,busy=false,closed=false,settling=false,durable=false,ready=false,revision=0,lastBot=-BOT_GAP;
  occupied=true;users.forEach(u=>reserved.add(u));
  const send=(i,msg)=>{const ws=peers[i];if(ws?.readyState===1)ws.send(JSON.stringify({...msg,matchId:id,seat:i+1}))};
  async function stop(keep=false){
   if(closed)return;
   closed=true;clearInterval(task);
   for(const ws of peers)if(ws?.readyState===1)ws.close();
   if(browser)void browser.close().catch(()=>{});
   current=null;
   if(durable&&keep){blocked++;console.error('[duel] terminal journal retained for recovery',id);return}
   if(durable){
    // Unsettled journal: cancel without result. If that fails, keep both accounts reserved until a restart recovers it.
    try{await journal.abort(id);durable=false}
    catch{blocked++;console.error('[duel] journal abort failed, accounts stay reserved',id);return}
   }
   occupied=false;users.forEach(u=>reserved.delete(u));
  }
  function attach(i,ws){
   const old=peers[i];
   peers[i]=ws;away[i]=0;
   if(old&&old!==ws&&old.readyState===1)old.close();
   ws.once('close',()=>{
    if(peers[i]!==ws||settling||closed)return;
    peers[i]=null;
    // A fresh match that never reached the board is cancelled, as before.
    if(!ready&&!saved)return void stop();
    away[i]=Date.now();
   });
   ws.duelInput=m=>{
    if(peers[i]===ws&&ready&&m.type==='play'&&m.matchId===id&&m.seq===seq[i]+1&&!pending[i])pending[i]=m;
   };
   if(ready)send(i,{type:'match_found',seed,modeId:mode});
  }
  async function play(i,cmd){
   if(!await game.play(i+1,cmd))return null;
   seq[i]++;
   return {type:'play',matchId:id,seq:cmd.seq,cardId:cmd.cardId,lane:cmd.lane,x:cmd.x};
  }
  async function bot(i){
   const v=await game.view(i+1),lane=Math.floor(v.snapshot.elapsed/3)%3;
   for(const cardId of v.own.hand){
    const c=await play(i,{type:'play',matchId:id,seq:seq[i]+1,cardId,lane,x:.35});
    if(c)return c;
   }
   return null;
  }
  async function advance(applied){
   const out=await game.step();
   const views=[await game.view(1),await game.view(2)];
   const hash=hashOf({out,views});
   revision++;
   return {verdict:out.verdict,views,hash};
  }
  async function settle(r){
     // A peer closing after the referee verdict cannot cancel delivery to its partner.
     settling=true;clearInterval(task);
     const captures=[r.verdict.captures[1],r.verdict.captures[2]];
     let data;
     if(journal)data=await journal.finish(id,r.verdict.winnerSeat,captures);
     else{
      const out=await admin.rpc('afp_native_finish',{p_room:id,p_mode:mode,p_users:users,
       p_winner:r.verdict.winnerSeat,p_stage:stage,p_captures:captures});
      if(out.error)throw Error('duel_settlement_failed');
      data=out.data;
     }
     if(![0,2].includes(data))throw Error('duel_settlement_failed');
     durable=false;
     for(const i of [0,1]){
      const peer=peers[i];
      if(!peer||peer.readyState!==1||peer.bufferedAmount>1024*1024)continue;
      try{send(i,{type:'battle_result',revision,lastSeq:seq[i],state:r.views[i],result:r.verdict})}
      catch{/* A failed per-seat send must not hide the other seat's result. */}
     }
     void stop();
  }
  async function tick(){
   if(closed||busy||settling)return;
   busy=true;
   try{
    const applied=[],now=Date.now();
    for(const i of [0,1]){
     const cmd=pending[i];pending[i]=null;
     const c=cmd&&await play(i,cmd);
     if(c)applied.push([i+1,c]);
    }
    const bots=[0,1].filter(i=>!peers[i]&&away[i]&&now-away[i]>=grace);
    if(bots.length&&revision-lastBot>=BOT_GAP){
     lastBot=revision;
     for(const i of bots){const c=await bot(i);if(c)applied.push([i+1,c])}
    }
    const r=await advance(applied);
    if(r.verdict)settling=true;
    if(journal)await journal.step(id,applied.length?applied:null,r.hash);
    if(closed)return;
    if(r.verdict){await settle(r);return}
    for(const i of [0,1]){
     const peer=peers[i];
     if(!peer)continue;
     // A slow peer is treated as away, not as a reason to end the match.
     if(peer.bufferedAmount>1024*1024){peer.close();continue}
     send(i,{type:'battle_state',revision,lastSeq:seq[i],state:r.views[i],result:null});
    }
   }catch(e){
    console.error('[duel] match stopped',id,e.message);
    void stop(settling);
   }finally{busy=false}
  }
  current={id,mode,users,attach};
  sockets.forEach((ws,i)=>ws&&attach(i,ws));
  if(saved){const t=Date.now();away[0]=away[1]=t}
  return (async()=>{
   try{
    if(closed)return;
    browser=await ref.chromium().launch({executablePath:env.CHROMIUM,chromiumSandbox:env.AFP_LOCAL_QA!=='1',args:['--disable-gpu']});
    if(closed){await browser.close();return}
    game=await openDuel(browser,html,{mode,id,seed,profiles,init:require('../headless/rng-split.cjs').initFor(env)});
    if(closed)return;
    if(saved){
     durable=true;
     let r=null;
     for(const event of saved.events){
      for(const [seat,cmd] of event??[]){
       if(![1,2].includes(seat)||!valid(cmd)||!await play(seat-1,cmd))throw Error('duel_replay_rejected');
      }
      r=await advance();
     }
     if(saved.events.length&&r.hash!==saved.digest)throw Error('duel_replay_mismatch');
     if(r?.verdict){settling=true;await settle(r);return}
    }else if(journal){
     await journal.open(id,{mode,seed,users,profiles,stage});
     durable=true;
    }
    if(closed)return;
    ready=true;
    for(const i of [0,1])send(i,{type:'match_found',seed,modeId:mode});
    task=setInterval(()=>{void tick()},100);
   }catch(e){void stop(settling);throw e}
  })();
 }
 async function start(mode,players){
  if(occupied||players.length!==2||players.some(p=>!p.ws.nativeDuel||p.user.isGuest))throw Error('duel_unavailable');
  const users=players.map(p=>p.user.id),sockets=players.map(p=>p.ws);
  if(new Set(users).size!==2)throw Error('duplicate_account');
  occupied=true;users.forEach(u=>reserved.add(u));
  const release=()=>{occupied=false;users.forEach(u=>reserved.delete(u))};
  let profiles;
  try{
   // Close before the board exists cancels the match, as before.
   const gone=new Promise(r=>sockets.forEach(ws=>ws.once('close',r)));
   const checked=(async()=>{
    profiles=await loadProfiles(admin,users,slots);
    if(!profiles)throw Error('trusted_profiles_required');
    const {data,error}=await admin.from('player_profiles').select('user_id,server_managed').in('user_id',users);
    if(error||users.some(uid=>!data?.some(p=>p.user_id===uid&&p.server_managed===true)))throw Error('managed_pair_required');
    return true;
   })();
   if(!await Promise.race([checked,gone.then(()=>false)])){release();checked.catch(()=>{});return}
  }catch(e){release();for(const ws of sockets)if(ws.readyState===1)ws.close();throw e}
  if(sockets.some(ws=>ws.readyState!==1)){release();for(const ws of sockets)if(ws.readyState===1)ws.close();return}
  const stage=profiles.map((p,i)=>mode==='arena'?Math.max(1,players[i].trophies):
   mode==='secret'?Math.min(3,Math.max(1,(p.af35Secret?.stage??0)+1)):0);
  return run({id:randomUUID(),seed:randomInt(1,2147483647),mode,users,profiles,stage},sockets,null);
 }
 // A returning player of the running match takes back its seat. Anything else is refused.
 function rejoin(uid,ws,matchId,mode){
  const i=current?.users.indexOf(uid);
  if(!current||current.id!==matchId||current.mode!==mode||i<0)throw Error('duel_match_not_found');
  current.attach(i,ws);
 }
 async function restore(j){
  journal=j;
  const [saved]=await j.load();
  if(!saved)return null;
  console.warn('[duel] recovering',saved.id,'steps',saved.events.length);
  run(saved,[null,null],saved).catch(e=>console.error('[duel] recovery cancelled',saved.id,e.message));
  return saved.id;
 }
 return {start,rejoin,restore,has:id=>reserved.has(id),status:()=>({occupied,blocked,match:current?.id??null})};
}
module.exports={factory};
