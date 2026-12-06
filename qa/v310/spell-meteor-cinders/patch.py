from pathlib import Path
import hashlib,base64,sys
p=Path(__file__).resolve().parent
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3ce7cc2ed356a6df7e55470748c258bedf916b15f06c68ab82a30514df2dd880'
s=raw.decode()
js=(p/'meteor.js').read_text().replace('@ATLAS@',base64.b64encode((p/'meteor.webp').read_bytes() if '--broken' not in sys.argv else b'broken').decode())
anchors=[
 ('const afV310WaveBurn=new WeakMap();',js+'const afV310WaveBurn=new WeakMap();'),
 ("k==='burn'&&(afV310DrawWaveBurn(u,v,now,d)||afV310Cinder(u,v,now,d))","k==='burn'&&(afV310DrawMeteor(u,v,now,d)||afV310DrawWaveBurn(u,v,now,d)||afV310Cinder(u,v,now,d))"),
 ("""    afV310MarkWaveBurn(before,e.dots?.burn,dps,o.dur);
   }else af327AddDot(e,o.dps*dm,o.dur,o.kind,team);""",
 """    afV310MarkWaveBurn(before,e.dots?.burn,dps,o.dur);
   }else if(sp.id==='ru_lava'&&o.kind==='burn'){
    const before=e.dots?.burn,dps=o.dps*dm;
    af327AddDot(e,dps,o.dur,o.kind,team);
    afV310MarkMeteor(before,e.dots?.burn,dps,o.dur);
   }else af327AddDot(e,o.dps*dm,o.dur,o.kind,team);""")]
for old,new in anchors:
 assert s.count(old)==1
 s=s.replace(old,new)
r=s
for old,new in reversed(anchors):
 assert r.count(new)==1
 r=r.replace(new,old)
assert r.encode()==raw
if '--red' in sys.argv:
 s=s.replace('afV310MarkMeteor(before,e.dots?.burn,dps,o.dur);','/* RED drop meteor provenance only */')
Path(sys.argv[2]).write_bytes(s.encode())
