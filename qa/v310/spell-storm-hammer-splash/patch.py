from pathlib import Path
import base64,hashlib,json,sys
base,out=map(Path,sys.argv[1:3]);s=base.read_bytes()
assert hashlib.sha256(s).hexdigest()=='2764b080d49110846d182a92b002ba0206bb2f3023b995db23692d54912d5a2d'
root=Path(__file__).resolve().parent
def one(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
uri='data:image/webp;base64,'+('INVALID!' if '--broken' in sys.argv else base64.b64encode((root/'splash.webp').read_bytes()).decode())
js=(root/'splash.js').read_bytes().replace(b'__BOLT_ATLAS__',json.dumps(uri).encode())
ins=b'function af327DrawFx(){';s=one(s,ins,js+ins)
ins=b'  if(f.ev&&now>=f.ev.t1&&(f.ev.fizzled||AFX.resolved(f)))continue;'
s=one(s,ins,b"  if(f.ev?.sp.id==='va_bolt')afV310BoltDraw(f.ev,now);\n"+ins)
i=s.rindex(b'function af327Resolve(ev){');p,q=s[:i],s[i:]
if '--red' not in sys.argv:
 old=b'total+=af327DealDamage(e,a,opt);'
 new=b"const dealt=af327DealDamage(e,a,opt);total+=dealt;if(dealt>0&&sp.id==='va_bolt'&&o.r&&single&&e!==single)afV310BoltRecord(ev,e,single);"
 q=one(q,old,new)
out.write_bytes(p+q)
