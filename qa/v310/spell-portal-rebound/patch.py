import hashlib, sys, base64
from pathlib import Path
here=Path(__file__).resolve().parent
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='39e35e66e65a347803243b1c763b546f18872943894933397c9ae77bcce6aa6e'
s=s.decode()
atlas=(here/'wave.webp').read_bytes() if '--broken' not in sys.argv else b'Not a WebP'
js=(here/'wave.js').read_text().replace('@ATLAS@',base64.b64encode(atlas).decode())
def swap(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
swap('const afV310HydraDose=new WeakSet();',js+'const afV310HydraDose=new WeakSet();')
swap("k==='burn'&&afV310Cinder(u,v,now,d)","k==='burn'&&(afV310DrawWaveBurn(u,v,now,d)||afV310Cinder(u,v,now,d))")
swap("else if(o.k==='dot'){for(const e of foes)af327AddDot(e,o.dps*dm,o.dur,o.kind,team);}","""else if(o.k==='dot'){for(const e of foes){
   if(sp.id==='ru_wave'&&o.kind==='burn'){
    const before=e.dots?.burn,dps=o.dps*dm;
    af327AddDot(e,dps,o.dur,o.kind,team);
    afV310MarkWaveBurn(before,e.dots?.burn,dps,o.dur);
   }else af327AddDot(e,o.dps*dm,o.dur,o.kind,team);
  }}""")
assert s.count("afV310MarkWaveBurn(before,e.dots?.burn,dps,o.dur);")==1
if '--red' in sys.argv:s=s.replace("afV310MarkWaveBurn(before,e.dots?.burn,dps,o.dur);","/* test mutation: drop provenance */")
Path(sys.argv[2]).write_bytes(s.encode())
