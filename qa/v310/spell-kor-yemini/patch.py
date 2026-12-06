from pathlib import Path
import hashlib,base64,json,sys
base,out=map(Path,sys.argv[1:3]);s=base.read_bytes()
assert hashlib.sha256(s).hexdigest()=='7038d4b8e013804eec4a7aad7e7882d642d97a0c4c76fd14839e860344b74506'
assets=Path(__file__).resolve().parent
uri='data:image/webp;base64,'+('INVALID!' if '--broken' in sys.argv else base64.b64encode((assets/'vow.webp').read_bytes()).decode())
js=(assets/'vow.js').read_bytes().replace(b'__VOW_ATLAS__',json.dumps(uri).encode())
i=s.index(b'function afStatusPaint(')
s=s[:i]+js+s[i:]
a=s.rindex(b'function af327Resolve(ev){')
p,q=s[:a],s[a:]
def one(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
mark=b'    f._af327BuffColor=sp.c;f._af327BuffUntil=elapsed+o.dur;}}'
if '--red' not in sys.argv:
 q=one(q,mark,b'    if(sp.id===\'ru_spirit\')afV310Vow.set(f,elapsed);else afV310Vow.delete(f);\n'+mark)
q=one(q,b'f.growUntil=Math.max(f.growUntil||0,elapsed+o.dur);f._af327BuffColor',b'f.growUntil=Math.max(f.growUntil||0,elapsed+o.dur);afV310Vow.delete(f);f._af327BuffColor')
s=p+q
key=b">now&&!afStatusPaint('buff',u,v,now,u._af327BuffUntil)"
s=one(s,key,b">now&&!afV310DrawVow(u,v,now)&&!afStatusPaint('buff',u,v,now,u._af327BuffUntil)")
out.write_bytes(s)
