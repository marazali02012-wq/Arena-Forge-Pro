"""Pinned V328 private QA composition. No game assets are stored here."""
import hashlib,json,os,re,subprocess,sys
from pathlib import Path
sha=lambda x:hashlib.sha256(x).hexdigest()
m=json.loads(Path(__file__).with_name('manifest.json').read_text())
s=Path(sys.argv[1]).read_bytes()
assert sha(s)==m['base']
pairs=[(x['old'].encode(),x['new'].encode()) for x in m['changes']]
assert len(pairs)==32
def apply(data,edits):
    for a,b in edits:
        assert data.count(a)==1,'missing or ambiguous anchor'
        data=data.replace(a,b,1)
    return data
out=apply(s,pairs)
assert sha(out)==m['candidate']
assert apply(out,[(b,a) for a,b in reversed(pairs)])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]]
assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
assert changed==[33]
subprocess.run(['node','--check'],input=b[33][1],check=True)
if len(sys.argv)>2:
    with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
    assert sha(Path(sys.argv[2]).read_bytes())==m['candidate']
print(json.dumps({'base':m['base'],'candidate':m['candidate'],'bytes':len(out),'anchors':32,'changed':changed,'reverse':True}))
