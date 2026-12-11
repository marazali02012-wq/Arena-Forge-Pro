"""Exact handshake candidate -> isolated Kolosus waiting panel and no bot fallback."""
from pathlib import Path
import hashlib,re,subprocess,sys
H=lambda b:hashlib.sha256(b).hexdigest()
base=Path(sys.argv[1]).read_bytes()
assert H(base)=='5d2722dbd50bbfe832cfb4ef60162a8d41d4b231908fc754ca3ea7b615e42082'
s=base; edits=[]
def edit(a,b):
 global s
 a,b=a.encode(),b.encode()
 assert s.count(a)==1, (a[:100],s.count(a))
 s=s.replace(a,b,1);edits.append((a,b))
edit('let session=null,root=null,activeTab=\'guild\',community=null,season=null,loading=false,lhsState=null,', '''let ktState=null,ktError='',ktBusy=false,ktReading=false,ktEpoch=0;
 let session=null,root=null,activeTab='guild',community=null,season=null,loading=false,lhsState=null,''')
edit("function open(tab='guild'){activeTab=tab;ensure().hidden=false;render();refresh().catch(e=>status(e.message));if(tab==='lhs')startLhsPolling();}","function open(tab='guild'){ktEpoch++;if(tab==='colossus'){ktState=null;ktError='';}activeTab=tab;ensure().hidden=false;render();refresh().catch(e=>status(e.message));if(tab==='lhs'||tab==='colossus')startLhsPolling();}")
edit('function close(){if(root)root.hidden=true;stopChatPolling();if(lhsPollTimer){clearInterval(lhsPollTimer);lhsPollTimer=null;}}','function close(){ktEpoch++;ktState=null;ktError=\'\';if(root)root.hidden=true;stopChatPolling();if(lhsPollTimer){clearInterval(lhsPollTimer);lhsPollTimer=null;}}')
edit('''  if(which==='colossus')return '<section class="afpce-card"><h3>KRİSTAL KOLOS SINAVI · İKİ GERÇEK OYUNCU</h3><p>Birliklerinle merkezdeki Kolosus kristalini ele geçir. 100 kontrol puanına ilk ulaşan taraf kazanır.</p><div class="afpce-banner">İki oyunculu deneme karşılaşması. Bu modda kupa ve ödül dağıtımı kapalı.</div><button class="afpce-action" data-act="colossus-start">İKİ OYUNCULU KOLOSUS MAÇI ARA</button><div class="afpce-status"></div></section>';''','''  if(which==='colossus')return ktMarkup();''')
edit(' function featureMarkup(which){',''' function ktMarkup(){
  const st=ktState,btn=(act,label)=>'<button type="button" class="afpce-action" data-act="'+act+'"'+(ktBusy?' disabled':'')+'>'+label+'</button>';
  let content='<p>Turnuva durumu yükleniyor…</p>';
  if(ktError)content='<p class="afpce-muted">'+esc(ktError)+'</p>'+btn('kt-refresh','TEKRAR DENE');
  else if(st){
   const count=Number.isInteger(st.queueCount)?Math.max(0,Math.min(4,st.queueCount)):0;
   if(st.status==='not_joined')content=btn('kt-join','4 KİŞİLİK TURNUVAYA KATIL');
   else if(st.status==='queue')content='<div class="afpce-kv"><div><b>'+count+'/4</b><small>GERÇEK OYUNCU</small></div></div><p>Dört oyuncu tamamlanınca iki ayrı yarı final açılır.</p>'+btn('kt-leave','KUYRUKTAN ÇIK');
   else if(st.status==='ready'&&ktValidMatch(st))content='<h3>'+(st.match.round==='final'?'FİNAL · 1V1':'YARI FİNAL · 1V1')+'</h3><p>Rakibin belli. Maça katıl.</p>'+btn('kt-play','MAÇA KATIL');
   else if(st.status==='waiting')content='<h3>FİNALİ BEKLİYORSUN</h3><p>Diğer yarı finalin sonucu doğrulandığında final açılacak.</p>';
   else if(st.status==='eliminated')content='<h3>ELENDİN</h3><p>Bu turnuvadaki maçların tamamlandı.</p>'+(st.phase==='complete'?btn('kt-join','YENİ TURNUVAYA KATIL'):'');
   else if(st.status==='champion'&&st.phase==='complete')content='<h3>TURNUVA ŞAMPİYONU</h3><p>Turnuvayı kazandın. Ödül dağıtımı henüz etkin değil.</p>'+btn('kt-join','YENİ TURNUVAYA KATIL');
   else content='<p>Turnuva durumu doğrulanamadı.</p>'+btn('kt-refresh','TEKRAR DENE');
  }
  return '<section class="afpce-card"><h3>KRİSTAL KOLOS SINAVI · 4 OYUNCU</h3><p>İki 1v1 yarı final, kazananlar arasında 1v1 final. Her maçta mevcut 100 kontrol puanı kuralı geçerli.</p><div class="afpce-banner">Deneme aşaması · Bot, kupa ve ödül dağıtımı kapalı.</div>'+content+'<div class="afpce-status" aria-live="polite"></div></section>';
 }
 function ktValidMatch(st){return !!(st&&st.status==='ready'&&st.match&&['semifinal','final'].includes(st.match.round)&&st.phase===st.match.round&&/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(String(st.match.id||'')));}
 async function refreshKt(){
  if(ktBusy||ktReading)return;ktReading=true;const epoch=ktEpoch;
  try{const r=await api('/api/v1/kolosus/state');if(epoch===ktEpoch){ktState=r.state||{status:'not_joined'};ktError='';}}
  catch(e){if(epoch===ktEpoch){ktState=null;ktError=e.message||'Turnuva sunucusuna ulaşılamadı.';}}
  finally{ktReading=false;}
 }
 async function ktAction(act){
  if(ktBusy)return;const epoch=++ktEpoch;ktBusy=true;ktError='';render();
  try{
   if(act==='kt-refresh'||act==='kt-play'){
    const r=await api('/api/v1/kolosus/state');if(epoch!==ktEpoch)return;
    ktState=r.state||{status:'not_joined'};
    if(act==='kt-play'){
     if(!ktValidMatch(ktState))throw new Error('Aktif turnuva eşleşmesi bulunamadı.');
     if(!window.AFPModeQueueV2||typeof window.AFPModeQueueV2.startModeQueue!=='function')throw new Error('Çevrim içi savaş kuyruğu yüklenmedi.');
     const id=ktState.match.id;close();window.AFPModeQueueV2.startModeQueue('colossus','duel',{tournamentMatchId:id});
    }
   }else if(act==='kt-join'||act==='kt-leave'){
    const r=await api('/api/v1/kolosus/'+(act==='kt-join'?'join':'leave'),'POST',{});if(epoch===ktEpoch)ktState=r.state||{status:'not_joined'};
   }
  }catch(e){if(epoch===ktEpoch){ktState=null;ktError=e.message||'Turnuva işlemi başarısız.';}}
  finally{ktBusy=false;render();}
 }
 function featureMarkup(which){''')
edit("else if(tab==='lhs')await refreshLhs();","else if(tab==='lhs')await refreshLhs();\n   else if(tab==='colossus')await refreshKt();")
edit("if(!root||root.hidden||activeTab!=='lhs')return;try{await refreshLhs();render();}","if(!root||root.hidden||!['lhs','colossus'].includes(activeTab))return;try{if(activeTab==='lhs')await refreshLhs();else await refreshKt();render();}")
edit("if(tab){activeTab=tab.dataset.tab;render();refresh().catch(err=>status(err.message));if(activeTab==='lhs')startLhsPolling();return;}","if(tab){ktEpoch++;activeTab=tab.dataset.tab;if(activeTab==='colossus'){ktState=null;ktError='';}render();refresh().catch(err=>status(err.message));if(activeTab==='lhs'||activeTab==='colossus')startLhsPolling();return;}")
edit("if(act==='colossus-start'){if(!window.AFPModeQueueV2||typeof window.AFPModeQueueV2.startModeQueue!=='function')throw new Error('Çevrim içi savaş kuyruğu yüklenmedi.');close();window.AFPModeQueueV2.startModeQueue('colossus','duel');return;}","if(['kt-join','kt-leave','kt-play','kt-refresh'].includes(act)){await ktAction(act);return;}")
# Central choice filter + direct fallback guard; retry gets authoritative fresh assignment.
edit(' function offerChoices(id,requestedEngine,list,reason,message){',''' function offerChoices(id,requestedEngine,list,reason,message){
  if(id==='colossus')list=list.filter(k=>k!=='bot');''')
edit("if(k==='retry'){clearChoices();startQueue(id,requestedEngine);return;}","if(k==='retry'){clearChoices();if(id==='colossus'){closeOverlay();window.AFPCommunityEventCenterV36026?.open('colossus');return;}startQueue(id,requestedEngine);return;}")
edit(' function runLocalBotFallback(id,requestedEngine,reason,disguise){',''' function runLocalBotFallback(id,requestedEngine,reason,disguise){
  if(id==='colossus')throw new Error('Kolosus turnuvasında bot maçı yasak.');''')
edit("  queueOptions=queueOptions||{};\n  if(id==='lhs')", "  queueOptions=queueOptions||{};\n  if(id==='colossus'&&!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(String(queueOptions.tournamentMatchId||''))){window.AFPCommunityEventCenterV36026?.open('colossus');return true;}\n  if(id==='lhs')")
# Preserve explicit offline/solo Kolosus path; only online queue candidate changed.
back=s
for a,b in reversed(edits):
 assert back.count(b)==1
 back=back.replace(b,a,1)
assert back==base
pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=re.findall(pat,base,re.S|re.I),re.findall(pat,s,re.S|re.I)
assert len(a)==len(b)
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
assert len(changed)==2,changed
for i in changed:subprocess.run(['node','--check'],input=b[i],check=True)
with Path(sys.argv[2]).open('xb') as f:f.write(s)
print('SHA256',H(s),'bytes',len(s),'changed scripts',changed,'reverse exact, syntax PASS')
