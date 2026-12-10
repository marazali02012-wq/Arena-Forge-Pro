"""Offline six-way QA composition; exact source pins, no patch script execution."""
import ast
import sys
from hashlib import sha256
from pathlib import Path

BASE='866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249'
MID_G10='ed401c7e97d961a3d06ed666ba5b04f214c0d213b8aa50044f367fff576e906e'
MID_A08='b8b3004169a3375143d9285626a16f7bb66bdbeccc4956c20b9b26ac017cc3bb'
G10_SCRIPT='5b00198fabb0fc8e84a675f854b6da0ffa80180e08115c2ec1ab9d49e605e5f1'
A08_SCRIPT='3705eaa07f1e238502e507084590dd957568aad03dbb9aecfa84d4d42cca2223'
TARGET='0be1f941d3a0b38c77e9f0865f9e782530087061f9527f5baeee6029da8e2bd4'

def require(ok,label):
    if not ok: raise SystemExit(label)

def digest(b): return sha256(b).hexdigest()

def pinned(name,sha):
    raw=name.read_bytes()
    require(digest(raw)==sha,f'Wrong bytes: {name}')
    return raw

def apply(data,hunks):
    for old,new in hunks:
        require(data.count(old)==1 and data.count(new)==0,'Nonunique/overlapping source anchor')
        data=data.replace(old,new,1)
    return data

def undo(data,hunks):
    for old,new in reversed(hunks):
        require(data.count(new)==1,'Nonunique reverse anchor')
        data=data.replace(new,old,1)
    return data

src,g10,a08,out=map(Path,sys.argv[1:])
raw=pinned(src,BASE)
tree=ast.parse(pinned(g10,G10_SCRIPT))
g={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('a','b')}
gh=[(g['a'],g['b'])]
tree=ast.parse(pinned(a08,A08_SCRIPT))
ah=[tuple(ast.literal_eval(arg).encode() for arg in n.value.args) for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='change']
require(len(ah)==4 and all(len(x)==2 for x in ah),'Unexpected A08 hunks')
x,y=apply(raw,gh),apply(raw,ah)
require(digest(x)==MID_G10 and digest(y)==MID_A08,'Single patch intermediate mismatch')
a,b=apply(x,ah),apply(y,gh)
require(a==b and undo(a,gh+ah)==raw and undo(b,ah+gh)==raw,'Order/roundtrip mismatch')
require(digest(a)==TARGET,'Final byte hash mismatch')
with out.open('xb') as f: f.write(a)
print(digest(a))
