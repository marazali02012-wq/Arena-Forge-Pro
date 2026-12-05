from pathlib import Path
import json,sys,hashlib
a,b=[Path(p).read_text() for p in sys.argv[1:3]]
for k in (' const geometry=',' const embedded='):
 def f(s):return json.JSONDecoder().raw_decode(s[s.index(k)+len(k):])[0]
 A=f(a);B=f(b);assert A==B
 print(k,len(A),hashlib.sha256(json.dumps(A,ensure_ascii=False,separators=(',',':')).encode()).hexdigest())
def x(s):
 i=s.index('const AFP298_SHEETS');return s[i:s.index('const AFP298_META',i)]
assert x(a)==x(b)
print('AFP298 atlas',hashlib.sha256(x(a).encode()).hexdigest())
