"""Offline audit of the archived V310 private-message fix, no source mutation."""
import hashlib
import json
import runpy
import sys
from pathlib import Path

PATCH_SHA='af137bf54bbb6223b9663521e6f8f4d4dc7c101beaafd14edd6228269bd3b812'

def classify(raw, patches):
    counts=[{'old':raw.replace(b.encode(),b'').count(a.encode()),'new':raw.count(b.encode())} for a,b in patches]
    status='old' if all(c=={'old':1,'new':0} for c in counts) else 'fixed' if all(c=={'old':0,'new':1} for c in counts) else 'mixed-or-unknown'
    return {'status':status,'anchors':counts,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}

def main(argv):
    patch=Path(argv[1]); assert hashlib.sha256(patch.read_bytes()).hexdigest()==PATCH_SHA,'Wrong archived patch'
    patches=runpy.run_path(str(patch))['PATCHES']; assert len(patches)==5
    old=b'\n'.join(a.encode() for a,b in patches)
    new=b'\n'.join(b.encode() for a,b in patches)
    assert classify(old,patches)['status']=='old'
    assert classify(new,patches)['status']=='fixed'
    assert classify(old+new,patches)['status']=='mixed-or-unknown'
    assert classify(old+old,patches)['status']=='mixed-or-unknown'
    assert classify(b'',patches)['status']=='mixed-or-unknown'
    results={}
    for arg in argv[2:]:
        path,expected=arg.rsplit('=',1); raw=Path(path).read_bytes(); row=classify(raw,patches)
        assert row['sha256']==expected, f'Wrong source bytes: {path}'
        results[Path(path).name]=row
    print(json.dumps({'static_only':True,'source_mutated':False,'self_checks':5,'results':results},indent=2))

if __name__=='__main__': main(sys.argv)
