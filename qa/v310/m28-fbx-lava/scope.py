from pathlib import Path
import json,hashlib,sys
a,b=[Path(p).read_text() for p in sys.argv[1:3]]
for k in (' const geometry=',' const embedded=','var AF285_DOME_SRC='):
 def f(s):
  p=s[s.index(k)+len(k):]
  return p.split('\n',1)[0] if k.startswith('var') else json.JSONDecoder().raw_decode(p)[0]
 A=f(a);B=f(b);assert A==B
 print(k,len(A),hashlib.sha256(json.dumps(A,ensure_ascii=False,separators=(',',':')).encode()).hexdigest())
def sheet(s):
 i=s.index('const AFP298_SHEETS');j=s.index('const AFP298_META',i)
 return s[i:j]
A,B=sheet(a),sheet(b);assert A==B
print('AFP298_SHEETS',len(A),hashlib.sha256(A.encode()).hexdigest())
