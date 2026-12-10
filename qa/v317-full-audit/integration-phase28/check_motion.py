#!/usr/bin/env python3
"""Independent compatibility gate for isolated M01 V2; not visual acceptance."""
import hashlib, re, subprocess, tempfile, json, argparse
from pathlib import Path
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
CANDIDATE='efd46f6bfe8f363057e465a830e6a69a7f77f7a2515385c8dc7b84c7d0061d37'

def digest(b): return hashlib.sha256(b).hexdigest()
def require(ok, reason):
    if not ok: raise ValueError(reason)
def scripts(b):
    return re.findall(rb'<script\b([^>]*)>(.*?)</script\s*>', b, re.I|re.S)
def verify(base, candidate, old, new):
    require(digest(base)==BASE,'wrong base')
    require(digest(candidate)==CANDIDATE,'wrong candidate')
    require(base.count(old)==1 and candidate.count(new)==1,'ambiguous anchor')
    require(base.replace(old,new,1)==candidate and candidate.replace(new,old,1)==base,'nonlocal change')
    a,b=scripts(base),scripts(candidate)
    require(len(a)==len(b),'script count changed')
    diff=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    require(len(diff)==1,'more than one script changed')
    i=diff[0];require(a[i][0]==b[i][0] and a[i][1].replace(old,new,1)==b[i][1],'script boundary changed')
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'changed.js'; f.write_bytes(b[i][1]); subprocess.run(['node','--check',str(f)],check=True,capture_output=True)
    return {'base_sha256':BASE,'candidate_sha256':CANDIDATE,'script_count':len(a),'changed_script_index':i,'changed_script_syntax':'PASS','outside_anchor':'BYTE_IDENTICAL','rollback':'PASS','visual_acceptance':False,'natural_match':False,'release_approval':False}

if __name__=='__main__':
    import runpy
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('builder',type=Path);p.add_argument('candidate',type=Path);args=p.parse_args()
    patch=runpy.run_path(str(args.builder));base=args.base.read_bytes(); candidate=args.candidate.read_bytes();out=verify(base,candidate,patch['OLD'],patch['NEW']);
    for label,b,c in [('candidate_mutation',base,candidate+b' '),('base_mutation',base+b' ',candidate)]:
        try:verify(b,c,patch['OLD'],patch['NEW'])
        except ValueError:out[label]='REJECTED'
        else:raise RuntimeError(label+' escaped gate')
    print(json.dumps(out,indent=2))
