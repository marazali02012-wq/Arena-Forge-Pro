"""Exact post-12244722 QA delta. Reserve the overdue unit's first bake slot.
No gameplay, draw ordering, budget or atlas changes. Keep original for rollback.
"""
import hashlib,sys
from pathlib import Path
BASE='9d20705bf2df2626b1c7f589097f12c81f5a28bc1c644ab92fdd1ac29e41fa04'
OUT='1554cb9569f2461a97640f40895bc0f8102b6d10aac8eec8f543f6b248f1b3cf'
OLD=b'if(due&&(!afSkinTurn||changed)&&af318SkinMade<4'
NEW=b'if(due&&!afSkinTurn&&af318SkinMade<4'
def sha(p):return hashlib.sha256(p).hexdigest()
def build(p):
    assert sha(p)==BASE
    assert p.count(OLD)==1 and NEW not in p
    out=p.replace(OLD,NEW,1)
    assert out.count(NEW)==1 and out.replace(NEW,OLD,1)==p
    assert sha(out)==OUT
    return out
if __name__=='__main__':
    src,dst=map(Path,sys.argv[1:])
    out=build(src.read_bytes())
    with dst.open('xb') as f:f.write(out)
    print(sha(out))
