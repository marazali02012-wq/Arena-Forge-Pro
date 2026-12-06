from pathlib import Path
import sys,hashlib
base,out=map(Path,sys.argv[1:3]);s=base.read_bytes()
assert hashlib.sha256(s).hexdigest()=='a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf'
js=(Path(__file__).parent/'wind3d.js').read_bytes()
def one(text,a,b):
 assert text.count(a)==1,a
 return text.replace(a,b)
if '--disabled' in sys.argv:js=one(js,b"const gl=canvas.getContext('webgl',{",b"const gl=false&&canvas.getContext('webgl',{")
key=b'function af327DrawFx(){'
s=one(s,key,js+b'\n'+key+b'\n afV310RealSpellsBegin();')
key=b'  if(f.ev&&now>=f.ev.t1&&(f.ev.fizzled||AFX.resolved(f)))continue;'
s=one(s,key,b"  if(f.ev?.sp?.id==='va_storm')afV310RealWindDraw(f.ev,now);\n"+key)
key=b' s.fx=keep;'
s=one(s,key,b' afV310RealSpellsComposite();\n'+key)
a=s.rindex(b'function af327Resolve(ev){');p,q=s[:a],s[a:]
if '--red' not in sys.argv:
 key=b"else if(o.k==='push'){for(const e of foes)af327Push(e,o.d,team);}"
 q=one(q,key,b"else if(o.k==='push'){for(const e of foes){const from=e.x;af327Push(e,o.d,team);if(sp.id==='va_storm')afV310RealWindRecord(ev,e,from);}}")
out.write_bytes(p+q)
