// Runs in the existing network closure, so accounts and endpoint validation stay shared.
let fourSocket=null;
window.afpJoinFour=async function(status,hide){
 if(fourSocket){fourSocket.cancelled=true;fourSocket.close();fourSocket=null;status('Arama iptal edildi.');return}
 let matchId=null,adapter=null,deadline=0,owner=null;
 async function connect(){
   if(window.AFPModeNetworkV1.sessionNeedsRefresh())await window.AFPModeNetworkV1.refreshSession();
   const hello=createHandshake('colossus',{partySize:4});
   const uid=window.AFPOnlineSyncV68?.selfUserId?.()||JSON.parse(localStorage.getItem('afpSupabaseSessionV1')||'null')?.user?.id;
   if(!uid||hello.accessToken.startsWith('guest:')||(owner&&owner!==uid))throw Error('2v2 için aynı hesapla giriş yapmalısın.');
   owner=uid;
   if(fourSocket)return;
   const s=fourSocket=new WebSocket(TRUSTED_WS_URL);
   s.onopen=()=>s.send(JSON.stringify(matchId?{...hello,type:'rejoin',matchId}:hello));
   s.onmessage=e=>{
     const m=JSON.parse(e.data);
     if(s!==fourSocket)return;
     if(m.type==='queue_waiting')status('Kolosus 2v2 · '+m.queueSize+'/4 · İptal için tekrar dokun.');
     if(m.type==='server_error'){s.cancelled=true;s.close();status('2v2 bağlantısı kurulamadı. Oturumunu ve sürümü kontrol et.');return}
     if(m.type==='match_found'){
       if(matchId&&matchId!==m.matchId){s.close();return}
       matchId=m.matchId;
       if(!adapter){hide();adapter=window.afpFourSeat(false,matchId,m.seed)}
       adapter.connect(s);
     }
   };
   s.addEventListener('message',e=>{
     const m=JSON.parse(e.data);
     if(m.type==='battle_state')deadline=0;
     if(m.type==='battle_result'){s.cancelled=true;setTimeout(()=>s.close(),0)}
   });
   s.onclose=()=>{
     if(s!==fourSocket)return;
     fourSocket=null;
     if(s.cancelled&&!adapter)return;
     if(adapter&&!s.cancelled){
       deadline ||= Date.now()+25000;
       if(Date.now()<deadline){setTimeout(()=>connect().catch(()=>adapter.abort()),900);return}
     }
     if(adapter)adapter.abort();else status('Eşleşme kapandı.');
   };
 }
 status('Kolosus 2v2 aranıyor…');
 await connect();
};
