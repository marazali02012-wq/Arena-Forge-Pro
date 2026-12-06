import sys,hashlib,re
from pathlib import Path
A,B=[Path(x).read_bytes() for x in sys.argv[1:3]]
def cut(s):
 a=s.index(b'function afM30Draw(f,p)')
 z=s.index(b'let afM01ArcBudget=0;',a)
 return s[:a],s[a:z],s[z:]
a,x,z=cut(A);b,y,w=cut(B)
assert a==b and z==w and x!=y
assert b'ctx.save();ctx.translate(cx,y);ctx.scale(d,1);' in y and b'}finally{ctx.restore();}' in y
assert b'Render' not in y
print('M30 local draw scope only', hashlib.sha256(B).hexdigest())
