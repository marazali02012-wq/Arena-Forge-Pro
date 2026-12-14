"""Keep preexisting help and translation strings consistent with general policy."""
from pathlib import Path
import hashlib,re,subprocess,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='464ba52a05a9c56e4a5db6fc67d1df8c26969a296b376bd8ae18d4eecea6e710'
EDITS=[
 ('Gizlilik: Profil ve ayarlar bu cihazda saklanır. Yalnızca hesapla giriş yaparsan bulut yedeği ve çevrim içi özellikler için veri sunucuya gönderilir (ayrıntı: Gizlilik ve koşullar).','Gizlilik: Profil ve ayarlar cihazda saklanır. Çevrim içi hizmetler teknik bağlantı ve ilgili hesap verilerini işleyebilir (ayrıntı: Gizlilik ve koşullar).',2),
 ('Privacy: profile and settings are stored on this device. Data is sent to a server only if you sign in, for cloud backup and online features (details: Privacy and terms).','Privacy: profile and settings are stored on this device. Online services may process connection and relevant account data (details: Privacy and terms).',1),
 ('Kredilerini görünümlere ve yadigârlara harca. Gerçek parayla satın alma yoktur.','Kredilerini görünümlere ve yadigârlara harca. İsteğe bağlı ücretli paketlerin durumu mağazada gösterilir.',1),
 ('Spend your credits on looks and relics. There are no real-money purchases.','Spend your credits on looks and relics. Availability of optional paid packs is shown in the store.',1)]
def apply(raw,edits):
 for a,b,n in edits:
  a,b=a.encode(),b.encode();assert raw.count(a)==n and raw.count(b)==0;raw=raw.replace(a,b)
 return raw
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE;out=apply(raw,EDITS);assert apply(out,[(b,a,n) for a,b,n in reversed(EDITS)])==raw
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in (raw,out)];assert len(a)==len(b)==116
 changes=[i for i,(x,y) in enumerate(zip(a,b)) if x[0]!=y[0]];assert changes==[33,86],changes
 for i in changes:subprocess.run(['node','--check'],input=b[i][1],check=True)
 assert b'const GROWTH_SALES=false;' in out
 with open(sys.argv[2],'xb') as f:f.write(out)
 print(sha(out),len(out),changes,'exact reverse')
