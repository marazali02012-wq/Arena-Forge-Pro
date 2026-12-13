'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
function bridge(){
 window.afpManagedMode=function(){
   const uid=currentUid();
   return Boolean(uid&&localOwner()===uid&&localStorage.getItem('afpManagedOwner')===uid);
 };
 window.afpReadMode=async function(room,mode,store){
   const uid=currentUid(),seen=lastSeenCloud();
   if(!window.afpManagedMode()||!seen||!room)return false;
   for(const ms of [0,500,1500,3000]){
     if(ms)await new Promise(resolve=>setTimeout(resolve,ms));
     requireSameUid(uid);
     if(!window.afpManagedMode()||lastSeenCloud()?.revision!==seen.revision)return false;
     let r;
     try{
       r=await request('/rest/v1/rpc/afp_my_mode_receipt',{method:'POST',body:JSON.stringify({p_room:room})},true);
     }catch(err){
       // Read-only receipt RPC: retry within the existing finite schedule.
       requireSameUid(uid);
       if(!window.afpManagedMode()||lastSeenCloud()?.revision!==seen.revision)return false;
       if(ms===3000)throw err;
       continue;
     }
     requireSameUid(uid);
     if(!window.afpManagedMode()||lastSeenCloud()?.revision!==seen.revision)return false;
     if(!r)continue;
     if(r.mode!==mode||!r.record||r.revision!==seen.revision+1)return false;
     if(!store(r.record))return false;
     rememberCloud(seen.level,seen.coins,r.revision);
     return true;
   }
   return false;
 };
}
function patch(src){
 function edit(a,b){assert.equal(src.split(a).length,2,a);src=src.replace(a,()=>b)}
 edit('  async function cloudHead(uid){','('+bridge.toString()+')();\n  async function cloudHead(uid){');
 edit('nickname,level,coins,save_data,save_revision&','nickname,level,coins,save_data,save_revision,server_managed&');
 edit('rememberCloud(row.level,row.coins,row.save_revision);',`rememberCloud(row.level,row.coins,row.save_revision);
    localStorage.setItem('afpManagedOwner',row.server_managed===true?loginUid:'');`);
 edit('      endGame(v,txt,opts);',`      const managed=window.afpManagedMode?.()&&ctx?.matchId;
      const room=ctx?.matchId;
      const fresh=!opts.suppressRewards;
      if(managed){opts.suppressRewards=true;opts.__rewardNote='Sunucu kaydı bekleniyor.';}
      endGame(v,txt,opts);
      // Server trophy receipt for this match: applied once, only when it names this room and was paid now.
      let cupNote='';const cup=info?.trophy;
      if(managed&&st==='rewarded'&&fresh&&cup&&cup.ok===true&&cup.authoritative===true&&cup.applied===true&&cup.duplicate!==true&&
         String(cup.roomId||cup.matchId||'')===String(room)&&Number.isInteger(cup.after)&&cup.after>=0&&cup.after<=20000&&Number.isInteger(cup.delta)){
        const before=profile.trophies;profile.trophies=cup.after;
        try{if(saveProfile()===false)throw Error('storage');cupNote=' Kupa '+(cup.delta>0?'+':'')+cup.delta+', toplam '+cup.after+'.';
          window.dispatchEvent(new Event('afp:trophies-changed'));}
        catch{profile.trophies=before}
      }
      {const line=$('rewardLine');if(line&&cupNote)line.textContent='Sunucu kaydı bekleniyor.'+cupNote;}
      if(managed&&st==='rewarded'){
        const ownerProfile=profile;
        window.afpReadMode(room,modeId,record=>{
          if(profile!==ownerProfile||playing)return false;
          const previous=profile.afpModeRewards;
          profile.afpModeRewards={...previous,[modeId]:record};
          try{if(saveProfile()===false)throw Error('storage')}
          catch{profile.afpModeRewards=previous;return false}
          return true;
        }).catch(()=>false).then(ok=>{
          // A late receipt still settles normally, but it cannot paint a newer result screen.
          if(profile!==ownerProfile||playing||window.__AFPOnlineContext!==ctx)return;
          const line=$('rewardLine');
          if(line)line.textContent=(ok?'Mod ödülü sunucu kaydından alındı.':'Bulut kaydını kontrol et.')+cupNote;
          if(ok)window.__AFPModeRewardPanelRefreshV37858?.();
        });
      }`);
 edit('window.afpFourSeat=function(referee,matchId,seed,profiles){','window.afpFourSeat=function(referee,matchId,seed,profiles,nativeMode){');
 edit("api.startOnlineBattle('colossus',seed,commander,matchId,referee?1:2);","api.startOnlineBattle(nativeMode||'colossus',seed,commander,matchId,referee?1:2);");
 edit('       const boss=window.__AFPColossusState;\n       window.fourState=',`       if(nativeMode){
         if(m.result){
           finished=true;
           const winner=m.result.winnerSeat;
           api.finishAuthoritativeResult(winner===0?'draw':winner===m.seat?'win':'loss','',{state:'rewarded',trophy:m.trophy||null});
         }
         return;
       }
       const boss=window.__AFPColossusState;
       window.fourState=`);
 edit("  try{c=API.connect(id,{partySize:2,tournamentMatchId:queueOptions.tournamentMatchId});",`  if(window.afpManagedMode?.()&&['arena','dark','secret','flag'].includes(id)&&!window.__AFPFriendSocket?.active?.()){
   endSession();stopClock();
   if(window.AFPLocalProfileV165&&!window.AFPLocalProfileV165.isCurrentContext()){
     setStatus('Hesap değişti. Oyunu yeniden aç.','Oturum','done');return true;
   }
   // Same return window as Kolosus 2v2: the server bot plays after 25 s, a returning player takes the seat back.
   let adapter,matchId=null,deadline=0;
   const open=()=>{
    const hello=API.createHandshake(id,{partySize:2});
    const ws=active=new WebSocket(url);
    let done=false;
    ws.onopen=()=>{if(gen===queueGen&&active===ws)ws.send(JSON.stringify(matchId?{...hello,nativeDuel:1,rejoinMatchId:matchId}:{...hello,nativeDuel:1}));else ws.close()};
    ws.addEventListener('message',e=>{
     if(active!==ws)return;
     const m=JSON.parse(e.data);
     if(m.type==='battle_state')deadline=0;
     if(m.type==='battle_result')done=true;
    });
    ws.onmessage=e=>{
     if(gen!==queueGen||active!==ws)return;
     const m=JSON.parse(e.data);
     if(m.type==='queue_waiting')return searching();
     if(m.type==='server_error'){done=true;return ws.close()}
     if(m.type!=='match_found'||m.modeId!==id||(matchId&&m.matchId!==matchId)||!window.afpManagedMode()||
        API.createHandshake(id,{partySize:2}).accessToken!==hello.accessToken)return ws.close();
     try{
       matchId=m.matchId;
       if(!adapter){adapter=window.afpFourSeat(false,m.matchId,m.seed,null,id);dismissOverlay()}
       adapter.connect(ws);
     }catch{ws.close()}
    };
    ws.onclose=()=>{
     if(active!==ws)return;
     active=null;
     if(adapter&&!done&&gen===queueGen){
       deadline||=Date.now()+25000;
       if(Date.now()<deadline){setTimeout(()=>{if(gen===queueGen&&!active)open()},900);return}
     }
     if(adapter)adapter.abort();
     else if(gen===queueGen)setStatus('Hakem bağlantısı kapandı.','Bağlantı','done');
    };
   };
   open();
   return true;
  }
  try{c=API.connect(id,{partySize:2,tournamentMatchId:queueOptions.tournamentMatchId});`);
 return src;
}
module.exports={patch,bridge};
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx',mode:0o600});
