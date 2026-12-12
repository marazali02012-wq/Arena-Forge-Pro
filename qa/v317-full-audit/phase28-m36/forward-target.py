"""Exact M36-only forward eligibility patch; bytes reversible, no file write."""
import hashlib
PIN='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
OLD=b'c.t.team!==u.team&&c.t.lane===u.lane?c.t:af285Front(u,unitAttackRange(u)+.03)[0];'
NEW=b'c.t.team!==u.team&&c.t.lane===u.lane&&dir*(c.t.x-u.x)>=-.006?c.t:af285Front(u,unitAttackRange(u)+.03)[0];'
def apply(src):
    assert hashlib.sha256(src).hexdigest()==PIN
    begin=src.index(b'AF285_DEFS.af37_alev_silahcisi={')
    end=src.index(b'\n};',begin)+3
    segment=src[begin:end]
    assert segment.count(OLD)==1 and segment.count(NEW)==0
    p=begin+segment.index(OLD)
    out=src[:p]+NEW+src[p+len(OLD):]
    assert out[:p]+OLD+out[p+len(NEW):]==src
    return out

if __name__ == '__main__':
    import sys
    from pathlib import Path
    initial, output = map(Path, sys.argv[1:])
    out=apply(initial.read_bytes())
    target="6ff7692e5e1607384c0ff8fcb0f2a6687e10c7cbda70bbb02f86df23aaae3c0a"
    assert hashlib.sha256(out).hexdigest()==target
    with output.open("xb") as file:
        file.write(out)
    print(target)
