from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);assert src.resolve()!=dst.resolve() and not dst.exists()
a=src.read_bytes();assert hashlib.sha256(a).hexdigest()=='3f77f530d564407e37ec5267593117a21fd3348a11f65f08729bf829faff87c7'
changes=[
(b'x.ok!==true||x.authoritative!==true||x.duplicate===true||',b'x.ok!==true||x.authoritative!==true||x.applied!==true||x.duplicate===true||'),
(b'const paid=valid&&enabled&&!c.suspect;',b'const paid=valid&&x.applied===true&&enabled&&!c.suspect;'),
(b'setTimeout(()=>{\n    c.active=false;window.__AFPUseModeNetworkV1=false;clearMarker();',b'setTimeout(()=>{\n    if(ctx()!==c)return;\n    c.active=false;window.__AFPUseModeNetworkV1=false;clearMarker();')]
b=a
for x,y in changes:
 assert b.count(x)==1,(x,b.count(x));b=b.replace(x,y,1)
r=b
for x,y in reversed(changes):assert r.count(y)==1;r=r.replace(y,x,1)
assert r==a;dst.write_bytes(b);print(hashlib.sha256(b).hexdigest())
