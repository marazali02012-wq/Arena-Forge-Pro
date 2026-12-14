from pathlib import Path
import sys,hashlib,json
b=Path(sys.argv[1]).read_bytes();sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(b)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
a=b'if(t.hp<=0||t.team===f.team||t.lane!==f.lane||!units.includes(t))return false;\n  if(b.done)return true;'
z=a.replace(b't.hp<=0||',b't.hp<=0||t._afp177CaptiveBy||',1)
assert b.count(a)==1
q=b.replace(a,z,1);assert q.count(z)==1 and q.replace(z,a,1)==b
if len(sys.argv)==3:
 x=Path(sys.argv[2]).read_bytes();assert x.count(a)==1
 sys.stdout.buffer.write(x.replace(a,z,1))
else:print(json.dumps({'baseline':sha(b),'candidate':sha(q),'delta':len(q)-len(b),'exact_reverse':True}))
