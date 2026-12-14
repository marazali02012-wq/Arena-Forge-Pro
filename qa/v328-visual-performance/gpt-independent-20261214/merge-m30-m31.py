"""Merge only the two independently tested R4 visual functions; never a release gate."""
from pathlib import Path
from hashlib import sha256
import sys
PINS=('c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','99be80a45a9483575a06b7ad1068fb52091fde44fc8b74259f2b6863c526ed38','acddbb006d00ab0ba5ca16529c9f4eaa45a7bd9a9b85b72e4bc5cc57ceaa7a62')
OUT='9f04864b7bc6006b0df2ef9d36c4a897a9253485fe2a56a96e89ef97641033c3'
sha=lambda b:sha256(b).hexdigest()
def fn(raw,name):
    start=b'function '+name+b'('
    assert raw.count(start)==1
    i=raw.index(start)
    return raw[i:raw.index(b'\n}',i)+2]
def merge(stock,m30,m31):
    assert tuple(map(sha,(stock,m30,m31)))==PINS,'unverified inputs'
    a,b=fn(stock,b'afA06Draw'),fn(stock,b'afA07Draw')
    x,y=fn(m30,b'afA06Draw'),fn(m31,b'afA07Draw')
    assert m30.count(x)==m31.count(y)==stock.count(a)==stock.count(b)==1
    assert m30.replace(x,a)==stock and m31.replace(y,b)==stock
    result=stock.replace(a,x).replace(b,y)
    assert result==stock.replace(b,y).replace(a,x)
    assert result.replace(x,a).replace(y,b)==stock
    assert sha(result)==OUT
    return result
if __name__=='__main__':
    p,q,r,out=map(Path,sys.argv[1:5])
    data=merge(p.read_bytes(),q.read_bytes(),r.read_bytes())
    with out.open('xb') as f:f.write(data)
    print(sha(data))
