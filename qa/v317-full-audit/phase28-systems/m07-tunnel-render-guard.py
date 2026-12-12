# M07 Toprak Yarıcı: renderer-only enemy burrow position concealment.
# Exact baseline 79f029f5; no mechanics, asset, transport, published HTML or service change.
# Historical requirement: v310-SIFIRDAN-LISTE.md on restart/v310-original-baseline
# described ally-only travel trace and preserving opponent underground concealment.
# Desktop native controlled Canvas: 2 widths × 2 sides × 3 lanes × 46 ticks.
# Matched 552 ticks; enemy live moving trail draws 96→0, ally 96→96.
# Pre-burrow warning 48/48, emergence atlas 156/156, and all HP/positions/hits equal.
# Mid-lane 740 visual check: fixed entrance, early/late crack removed, eruption and -22 retained.
# Private proof Drive id 1zhntPBuYf1mY3356BeptdzMEzniCqfx9.
# Proof ZIP SHA256 b7b0e158b83b225be88979b0a30df98d6c2a791ac9f0e9ee9fed28c6e07cbb93.
# Summary SHA256 bcf0fcc3302ae8fc2435977a7f47a7c623aadc38c13902d14ce2a9e59fcee293.
# No natural full-match, production network, WebGL or physical Android validation.
import hashlib,mmap
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
OLD=b'AF285_VFX.tunnel_dirt = function(f, progress) {\n  const bond'
NEW=b"AF285_VFX.tunnel_dirt = function(f, progress) {\n  if (f.team === 'enemy') return;\n  const bond"
def pieces(doc,kind,extra=None):
    terms=[]
    if kind=='new':terms.append((OLD,NEW))
    if kind=='reverse':terms.append((NEW,OLD))
    if extra:terms.append(extra)
    last=0
    edits=[]
    for old,new in terms:
        k=doc.find(old)
        assert k>=0 and doc.find(old,k+len(old))<0
        edits.append((k,old,new))
    for k,old,new in sorted(edits):
        assert k>=last
        for n in range(last,k,262144):yield doc[n:min(k,n+262144)]
        yield new;last=k+len(old)
    for n in range(last,len(doc),262144):yield doc[n:n+262144]
def digest(it):
    h=hashlib.sha256()
    for a in it:h.update(a)
    return h.hexdigest()

CANDIDATE='8bb4b6bd99c4f34d80fe8e444ffc765e33511a29234ff3bb7750bb4075d93ebd'
if __name__=='__main__':
    import sys
    if len(sys.argv) not in (2,3) or (len(sys.argv)==3 and sys.argv[2]!='--reverse'):
        raise SystemExit('usage: m07_guard.py INPUT [--reverse] > OUTPUT')
    kind='reverse' if len(sys.argv)==3 else 'new'
    want,after=(CANDIDATE,BASE) if kind=='reverse' else (BASE,CANDIDATE)
    with open(sys.argv[1],'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as doc:
        if hashlib.sha256(doc).hexdigest()!=want:raise SystemExit('Input sha mismatch')
        if digest(pieces(doc,kind))!=after:raise SystemExit('Output sha mismatch')
        for block in pieces(doc,kind):sys.stdout.buffer.write(block)
