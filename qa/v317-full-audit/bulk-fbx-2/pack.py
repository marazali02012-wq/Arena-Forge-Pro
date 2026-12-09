import json,hashlib,sys
from pathlib import Path
a=Path(sys.argv[1])
rows=[
(22,'afn_ayaz_kalkanlisi','ayaz'),
(23,'afn_kehribar_sovalye','amber'),
(24,'afn_kutup_kiricisi','polar'),
(25,'afn_ocak_dovucusu','forge'),
(29,'afn_kok_titani','root'),
(37,'afn_el_arabali_topcu','cart'),
(38,'afn_donuk_mizrakci','frost-spear')]
out={}
for n,k,name in rows:
 p=a/f'm{n}-fbx-{name}'/'keys.json'
 raw=p.read_bytes()
 out[k]={'id':n,'sha256':hashlib.sha256(raw).hexdigest(),'k':json.loads(raw)}
print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
