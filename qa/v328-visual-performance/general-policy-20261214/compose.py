"""Versioned general policy; exact source anchors, no gameplay changes."""
from pathlib import Path
import hashlib,re,subprocess,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='0cfaa994b55302c83635c46ef18135189dca3ec4f340130227d51d93638a9e11'
NEXT='464ba52a05a9c56e4a5db6fc67d1df8c26969a296b376bd8ae18d4eecea6e710'
raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE
s=raw.decode();policy=Path(__file__).with_name('policy.html').read_text().rstrip('\n');assert "'" not in policy and '\n' not in policy
assert policy.count('data-afp-general-terms="2026-12-14"')==1 and policy.count('data-afp-privacy-revision="2026-12-14"')==1
info=re.findall(r"(?m)^  privacy:\['Gizlilik ve koşullar','[^\n]*'\],$",s);assert len(info)==1 and 'gerçek parayla satın alma yoktur' in info[0]
native=re.findall(r'<h2 id="afpAndroidPrivacyTitle">Arena Forge Pro Gizlilik Politikası</h2>\n.*?(?=\n<form method="dialog">)',s,re.S);assert len(native)==1
old='Google Play sipariş geçmişinden işlem durumunu ve uygulamanın Google Play destek bilgilerini kontrol edebilirsiniz.</p></details>'
new='Google Play sipariş geçmişinden işlem durumunu ve uygulamanın Google Play destek bilgilerini kontrol edebilirsiniz. Genel kullanım, topluluk, hesap güvenliği ve gizlilik koşulları Ayarlar → Gizlilik ve koşullar bölümündedir.</p></details>'
edits=[(info[0],"  privacy:['Gizlilik ve koşullar','"+policy+"'],"),(native[0],'<h2 id="afpAndroidPrivacyTitle">Arena Forge Pro Gizlilik ve Kullanım Koşulları</h2>\n'+policy),(old,new)]
out=s
for a,b in edits:
 assert out.count(a)==1;out=out.replace(a,b,1)
reverse=out
for a,b in reversed(edits):
 assert reverse.count(b)==1;reverse=reverse.replace(b,a,1)
assert reverse==s
out=out.encode();assert sha(out)==NEXT and len(out)==121673195
assert out.count(b'const GROWTH_SALES=false;')==1
pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in (raw,out)];assert len(a)==len(b)==116
changes=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changes==[19,33]
for i in changes:subprocess.run(['node','--check'],input=b[i][1],check=True)
with open(sys.argv[2],'xb') as f:f.write(out)
print(sha(out),len(out),'exact reverse; sales off')
