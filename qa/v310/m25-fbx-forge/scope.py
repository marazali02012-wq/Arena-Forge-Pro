from pathlib import Path
import json,sys,hashlib
a,b=[Path(q).read_text() for q in sys.argv[1:3]]
def read(s,k):return json.JSONDecoder().raw_decode(s[s.index(k)+len(k):])[0]
art=' const embedded=';geo=' const geometry='
for k in (art,geo):
 old=read(a,k);new=read(b,k)
 assert old==new
 print(k,len(old),hashlib.sha256(json.dumps(old,ensure_ascii=False,separators=(',',':')).encode()).hexdigest())
old=' const m24Keys='
assert a[a.index(old):].split('\n',1)[0]==b[b.index(old):].split('\n',1)[0]
