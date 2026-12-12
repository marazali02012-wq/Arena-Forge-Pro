import hashlib, json, mmap, sys
from pathlib import Path
from extract import P,slices,source_binary
OLD=b'c.t.team!==u.team&&c.t.lane===u.lane?c.t:af285Front(u,unitAttackRange(u)+.03)[0];'
NEW=b'c.t.team!==u.team&&c.t.lane===u.lane&&dir*(c.t.x-u.x)>=-.006?c.t:af285Front(u,unitAttackRange(u)+.03)[0];'
def digest(*pieces):
    h=hashlib.sha256()
    for p in pieces:h.update(p)
    return h.hexdigest()
def candidate(m):
    assert len(m)==92541377 and digest(m)==P
    b,e=slices(m);block=m[b:e]
    assert block.count(OLD)==1 and block.count(NEW)==0
    at=b+block.index(OLD)
    return at,digest(memoryview(m)[:at],NEW,memoryview(m)[at+len(OLD):]),block.replace(OLD,NEW)
if __name__=='__main__':
    path=Path(__file__).resolve().parent
    with open(sys.argv[1],'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
        at,pin,change=candidate(m)
        prefix=memoryview(m)[:at];suffix=memoryview(m)[at+len(OLD):]
        assert digest(prefix,OLD,suffix)==P
        (path/'candidate.js').write_bytes(source_binary(m,change))
        out={'source':P,'candidate':pin,'rollback':P,'delta':len(NEW)-len(OLD),'offset':at,'old_span_sha':digest(OLD),'new_span_sha':digest(NEW)}
        (path/'candidate.json').write_text(json.dumps(out,indent=2)+'\n')
        print(json.dumps(out))
        prefix.release();suffix.release()
