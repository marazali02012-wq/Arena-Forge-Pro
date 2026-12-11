# M10 Kızıl Düellocu: render receipt, exact one valid Duel Signature cast only.
# Match damage, marks, timing, captions, art and networking unchanged. No merge.
# Native desktop Canvas controlled A/B: 740/800 × both views × three lanes × hit/dodge/shield.
# 36 pairs, 1,692 tick pairs. False atlas paints 228 to 0; valid/absorbed 456 to 456.
# Fully absorbed HP delta 0 still marks and still paints. Unshielded special dealt 11 HP.
# Exact stock emits no M10 caption here (boss-only renderer and M10 not in gate set).
# Original runner archived its over-strict caption assertion; detached verifier checked complete trace.
# Visually checked 740 stock/new contact sheet and 800 enemy dodge; no whole-frame pixel-exact claim.
# Owner-only proof ZIP Drive 1seeGrLkU0Hj6-SYqucFIJJX_DXNCGyW4; SHA256 01cb26932417e002db0fdaef9ffb93d0bd18cbfdff74f616b8426456d0d095a4.
# Verified-summary SHA256: a08861d5dc731f33def0b573e36e877d688e00e05eae8c9cd4a4e9a1704fdcd4.
# Raw trace SHA256: 5d88ef5b9037a2e69ba9f7e51590644c0cb611ac96cd1b51af0d6a3f664ac9d0.
#!/usr/bin/env python3
"""Scoped reversible M10 stream transform. No HTML embedded; exact input pins."""
import hashlib, mmap, sys
from pathlib import Path

BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
CANDIDATE='6fbb88223ef935449510874c20ae255ba85be37c19b65d478e73ece4e06c58cc'
CHANGES=(
 (b'\nAF285_DEFS.af37_kizil_duellocu={\n',
  b'\nconst afM10DuelMarkReceipt=new WeakSet();\nAF285_DEFS.af37_kizil_duellocu={\n'),
 (b'    u._af285DuelTarget=t;u._af285DuelUntil=elapsed+3;\n    u._afTgt=t;\n    af285Dmg',
  b'    u._af285DuelTarget=t;u._af285DuelUntil=elapsed+3;\n    u._afTgt=t;\n    afM10DuelMarkReceipt.add(c);\n    af285Dmg'),
 (b"    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFieldReceipt.has(c))continue;",
  b"    if(u.heroType==='af37_kizil_duellocu'&&e.s===7&&when==='impact'&&!afM10DuelMarkReceipt.has(c))continue;\n    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFieldReceipt.has(c))continue;"),
)
def pieces(src, reverse=False):
    seq=[(b,a) if reverse else (a,b) for a,b in CHANGES]
    found=[]
    for a,b in seq:
        pos=src.find(a)
        if pos<0 or src.find(a,pos+len(a))!=-1:
            raise ValueError('M10 anchor missing or non-unique: '+repr(a))
        found.append((pos,a,b))
    last=0
    for pos,a,b in sorted(found):
        if pos<last:raise ValueError('M10 overlapping anchors')
        for i in range(last,pos,262144):
            yield src[i:min(pos,i+262144)]
        yield b
        last=pos+len(a)
    for i in range(last,len(src),262144):
        yield src[i:i+262144]

def data(src, reverse=False):
    """Validate both hashes before emitting/returning an iterable."""
    expect=CANDIDATE if reverse else BASE
    actual=hashlib.sha256(src).hexdigest()
    if not expect or actual!=expect:raise ValueError('unexpected input SHA '+actual)
    h=hashlib.sha256()
    for p in pieces(src,reverse):h.update(p)
    target=BASE if reverse else CANDIDATE
    if not target or h.hexdigest()!=target:raise ValueError('unexpected result SHA '+h.hexdigest())
    return pieces(src,reverse)

if __name__=='__main__':
    if len(sys.argv) not in (2,3) or (len(sys.argv)==3 and sys.argv[2]!='--reverse'):
        raise SystemExit('usage: m10_duel_receipt.py INPUT [--reverse], writes HTML to stdout')
    with Path(sys.argv[1]).open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as source:
        for part in data(source,len(sys.argv)==3):sys.stdout.buffer.write(part)
