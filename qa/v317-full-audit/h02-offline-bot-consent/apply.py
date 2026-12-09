from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b'
t=src.decode()
start=' function autoOpponent(){'
end='\n function rewardContext(){'
assert t.count(start)==1
a=t.index(start); b=t.index(end,a)
old=t[a:b]
for k in ('q.peerMatchSeen','disguiseName()','Rakip bulundu.','runLocalBotFallback'):
 assert k in old,k
new=""" function autoOpponent(){
  const q=session;if(!q||q.found)return;if(q.peerMatchSeen){pairedButFailed();return;}
  q.found=true;clearRoomArt();netHint('Gerçek rakip bulunamadı; bot maçı oyuncunun seçimine bağlı.',true);
  terminal=true;queueGen++;clearActive(true);window.__AFPOnlineMatchConnection=null;endSession();
  const why='GERÇEK RAKİP BULUNAMADI';
  setStatus('Gerçek rakip bulunamadı. Bot maçı kendiliğinden başlatılmadı.',why,'done');
  offerChoices(q.id,q.engine,q.id==='lhs'?['retry','cancel']:['bot','retry','cancel'],why);
 }"""
out=(t[:a]+new+t[b:]).encode()
Path(sys.argv[2]).write_bytes(out)
print('candidate',hashlib.sha256(out).hexdigest())
