"""Exact offline A09 composition after six QA freeze. Changes no shared helper."""
import ast
import re
import sys
from hashlib import sha256
from pathlib import Path

S='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
Q='0be1f941d3a0b38c77e9f0865f9e782530087061f9527f5baeee6029da8e2bd4'
P='05b1e10c8c26fdb81fa6794faadbad133d74091d5cdb424329a765aad8d4b455'
A='8d2f525c250ce5496871cd5fb25509d0929dfb98f821d1dd16126b8fec4338e9'
T='d159429acc5be36a690835a61e3078fb202228d044fbcb36a0536284ba33daa8'
def require(ok,message):
    if not ok: raise SystemExit(message)
def digest(b): return sha256(b).hexdigest()
def pinned(p,d):
    x=p.read_bytes()
    require(digest(x)==d,f'Unexpected SHA: {p}')
    return x
def segment(b,n):
    marker=b'function '+n.encode()+b'('
    require(b.count(marker)==1,f'Expected one declaration: {n}')
    data=b[b.index(marker):]
    eol=data.index(b'\n')
    if data[:eol].endswith(b'}'): return data[:eol]
    return data[:data.index(b'\n}')+2]
def apply(b,ed):
    for old,new in ed:
        require(b.count(old)==1 and b.count(new)==0,'A09 anchor lost or already applied')
        b=b.replace(old,new,1)
    return b
def undo(b,ed):
    for old,new in reversed(ed):
        require(b.count(new)==1,'A09 reverse anchor not unique')
        b=b.replace(new,old,1)
    return b

stock,six,script,out=map(Path,sys.argv[1:])
s,q,z=pinned(stock,S),pinned(six,Q),pinned(script,P)
astree=ast.parse(z)
ed=[tuple(ast.literal_eval(x).encode() for x in n.value.args) for n in astree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='e']
require(len(ed)==3 and all(len(h)==2 for h in ed),'Expected only 3 known render changes')
sh=('af285Free','af285Stun','af285Emit','af285At','af285Pos','af285Dir')
a09=('afM54Fly','afM54Cord')
a08=('afM59Draw','afM59FlightTip','afM59RasterSocket')
require(all(segment(s,n)==segment(q,n) for n in sh+a09),'Conflict in shared caster/Puppet helper')
a,t=apply(s,ed),apply(q,ed)
require(undo(a,ed)==s and undo(t,ed)==q,'Exact reverse mismatch')
require(digest(a)==A and digest(t)==T,'Unexpected isolated or seven-way output SHA')
require(all(segment(q,n)==segment(t,n) for n in sh+a08),'A09 touched shared/A08 helper')
with out.open('xb') as f:f.write(t)
print(digest(t), 'shared/helper exact and reverse verified')
