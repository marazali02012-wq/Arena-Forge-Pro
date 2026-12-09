"""Assemble exact Q06 and B07 HTML candidates; reject overlap and prove both reversals."""
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path
import sys

hashes = (
    '920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c',
    '18f77ce1304cc4492f36fac70b0b725b4cdb70482a5bd49c3ffa65ecd213394d',
    '5b3ae6869b031b1f0b64160ebf2d97fa6185887d4b25575463679cae5258d14f',
)
files = [Path(p).read_bytes() for p in sys.argv[1:4]]
assert tuple(sha256(f).hexdigest() for f in files)==hashes
base,q06,b07=(f.splitlines(keepends=True) for f in files)
def edits(branch,tag):
    return [(i,j,branch[k:l],tag) for op,i,j,k,l in SequenceMatcher(None,base,branch,autojunk=True).get_opcodes() if op!='equal']

def apply(*patches, skip=None):
    lines=[]
    end=0
    prev=None
    for i,j,p,tag in sorted(patches,key=lambda e:(e[0],e[1])):
        assert i>=end and i!=prev, ('overlapping or colliding edits',i,j,tag)
        if tag==skip: continue
        lines.extend(base[end:i])
        lines.extend(p)
        end,prev=j,i
    return b''.join(lines+base[end:])

q,r=edits(q06,'Q06'),edits(b07,'B07')
assert q and r
full=apply(*q,*r)
assert apply(*q,*r,skip='Q06')==files[2]
assert apply(*q,*r,skip='B07')==files[1]
assert full==apply(*r,*q)
# No asset URI line may occur among changes.
assert all(b'base64,' not in line for i,j,p,_ in q+r for line in base[i:j]+p)
Path(sys.argv[4]).write_bytes(full)
print('Q06:',len(q),'B07:',len(r),'SHA256:',sha256(full).hexdigest())
