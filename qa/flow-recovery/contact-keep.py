"""Keep narrow collision fix and reach cap; do not restore experimental render positions."""
from pathlib import Path
import sys,hashlib
a=Path(sys.argv[1]).read_bytes()
b=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(a).hexdigest()=='60826a74ed8585b954f348cab4d6146da3795fffc23b611d4a5b54ebd259cb00'
assert hashlib.sha256(b).hexdigest()=='b6c10399108c9b2a208b161b8c689df6f2e5d0ee5a2bd573108a6e3992c28b2e'
def take(s,start,stop):
    i=s.index(start);j=s.index(stop,i+len(start));return s[i:j]
def rep(x,y):
    global a
    assert a.count(x)==1,x[:90]
    a=a.replace(x,y)
rep(take(a,b'function af310MeleeClearance(',b'function moveUnitWithSpacing('),take(b,b'function afHeroicSpecialClearance(',b'function moveUnitWithSpacing('))
rep(b'ahead<=Math.abs(next-u.x)+.054&&!af264Hidden(other)',b'ahead<=Math.abs(next-u.x)+.070&&!af264Hidden(other)')
rep(b'lunge=Math.max(0,Math.min(px*.5,Math.abs(laneX(liveTgt.x)-x)-half-reach));',b'const cap=af310MeleeClearance(u,liveTgt)>.054?px*.22:px*.5;\n    lunge=Math.max(0,Math.min(cap,Math.abs(laneX(liveTgt.x)-x)-half-reach));')
Path(sys.argv[3]).write_bytes(a)
