"""V317: truthful local fallback status, preserving existing engine, time and rewards."""
import hashlib,sys
from pathlib import Path
BASE='8ab9a46be3ffccbc6dfd37722615e394261fc040514dbc74e58a2369b30ae7bd'
PATCHES=[
("const AUTO_MODES={arena:1,flag:1},SEARCH_MS=10000,AUTO_SEARCH_MS=SEARCH_MS;", "const AUTO_MODES={arena:1,flag:1},SEARCH_MS=60000,AUTO_SEARCH_MS=SEARCH_MS;"),
("q.found=true;clearRoomArt();netHint('10 saniyede iki cihaz aynı gerçek odaya bağlanamadı.',true);", "q.found=true;clearRoomArt();netHint('Arama süresinde gerçek rakip bulunamadı. Yerel bot savaşı hazırlanıyor.',true);"),
("b.disabled=true;b.textContent='RAKİP BULUNDU';}\n  const clk=", "b.disabled=true;b.textContent='BOT MAÇI';}\n  const clk="),
("setStatus('Rakip bulundu.','Karşılaşma bulundu','matched');\n  const prepAt=", "setStatus('Gerçek rakip bulunamadı. Yerel botla oynayacaksın.','BOT MAÇI · ÇEVRİM DIŞI','matched');\n  const prepAt="),
("if(left>3000)setStatus('Savaş hazırlanıyor…','HAZIRLIK','ready');else if(left>0)setStatus('SAVAŞA '+Math.max(1,Math.ceil(left/1000))+'…','ORTAK GERİ SAYIM','ready');else setStatus('SAVAŞ!','BAŞLA','ready');", "if(left>3000)setStatus('Bot savaşı hazırlanıyor…','BOT MAÇI · HAZIRLIK','ready');else if(left>0)setStatus('BOT SAVAŞINA '+Math.max(1,Math.ceil(left/1000))+'…','BOT MAÇI · GERİ SAYIM','ready');else setStatus('BOT SAVAŞI!','BOT MAÇI','ready');"),
("try{runLocalBotFallback(id,engine,'',{name:disguiseName()});dismissOverlay();}", "try{runLocalBotFallback(id,engine,'GERÇEK RAKİP BULUNAMADI',{name:disguiseName()});dismissOverlay();}"),
]
def apply(raw):
 if hashlib.sha256(raw).hexdigest()!=BASE:raise ValueError('Wrong V317 input')
 out=raw
 for old,new in PATCHES:
  a,b=old.encode(),new.encode()
  if out.count(a)!=1:raise ValueError('Unexpected anchor: '+old[:60])
  out=out.replace(a,b,1)
 rev=out
 for old,new in reversed(PATCHES):
  a,b=old.encode(),new.encode()
  if rev.count(b)!=1:raise ValueError('Reverse anchor mismatch')
  rev=rev.replace(b,a,1)
 if rev!=raw:raise ValueError('Reverse mismatch')
 return out
if __name__=='__main__':
 src,dst=map(Path,sys.argv[1:]);assert not dst.exists();data=apply(src.read_bytes());dst.write_bytes(data);print(hashlib.sha256(data).hexdigest())
