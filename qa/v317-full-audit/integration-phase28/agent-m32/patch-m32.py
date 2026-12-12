# 36/36 paired local Canvas cases: 740/800, both teams, all three lanes.
# Actual on-hit rings 0->372, absorbed/lethal 0->0; damage and arrow unchanged.
# Isolated candidate, not a full match/Android pass or shared merge.
"""Exact79 M32 scout marker only; the scout arrow and all mechanics stay untouched."""
import argparse,sys
from pathlib import Path
from hashlib import sha256
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
TRIAL='06e503aa239c065b666ea0489b42c35b75bb58be71471d360a9c4ea9b612de62'
OLD=b'if(AF285_VFX[k])AF285_VFX[k]=n;for(const k of ["steel_brace"'
NEW=b'if(AF285_VFX[k]){const draw=AF285_VFX[k];AF285_VFX[k]=k==="scout_mark"?function(f,p){if(f.card==="af37_kesifci")return draw(f,p);}:n;}for(const k of ["steel_brace"'
def apply(src, reverse=False):
    a,b,x,y=(TRIAL,BASE,NEW,OLD) if reverse else (BASE,TRIAL,OLD,NEW)
    if sha256(src).hexdigest()!=a or src.count(x)!=1 or src.count(y)!=0:
        raise ValueError('unexpected input or replacement context')
    out=src.replace(x,y,1)
    if sha256(out).hexdigest()!=b or out.count(y)!=1:
        raise ValueError('unexpected result')
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source', type=Path)
    p.add_argument('--emit',action='store_true')
    p.add_argument('--reverse',action='store_true')
    a=p.parse_args()
    raw=a.source.read_bytes()
    out=apply(raw,a.reverse)
    if apply(out,not a.reverse)!=raw: raise ValueError('inverse mismatch')
    if a.emit: sys.stdout.buffer.write(out)
    else: print(sha256(out).hexdigest())
