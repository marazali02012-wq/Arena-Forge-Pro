"""Private isolated M06/M40 union; no production or native acceptance."""
import hashlib,importlib.util,sys,os,re,subprocess,json
from pathlib import Path
sha=lambda b:hashlib.sha256(b).hexdigest()
def module(p,n):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
# receipt recipe, travel recipe, common, M06+M08, M40+M08, output
r,t,*paths=sys.argv[1:];base,m06,m40,dst=map(Path,paths)
r=module(r,'receipt');t=module(t,'travel')
a,b,c=[p.read_bytes() for p in [base,m06,m40]]
assert list(map(sha,[a,b,c]))==['4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337','9367c473c8c409fd8505c7d85a4520e9b4c50732d7d2ccc7d22ef99733b3c618','1d383aa043e67847a1fb366419a26c5243f9bdefad69fe8d6219140776062a84']
assert r.apply(a,r.EDITS)==b and t.apply(a,t.edits)==c
q=t.apply(b,t.edits);assert r.apply(c,r.EDITS)==q
assert r.apply(q,[(y,x) for x,y in r.EDITS[::-1]])==c
assert t.apply(q,[(y,x) for x,y in t.edits[::-1]])==b
assert r.apply(b,[(y,x) for x,y in r.EDITS[::-1]])==a
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
x,y=[list(re.finditer(pat,v,re.I|re.S)) for v in [a,q]];assert len(x)==len(y)==116
changed=[i for i,(u,v) in enumerate(zip(x,y)) if u[1]!=v[1]];assert changed==[32,33]
for i in changed:subprocess.run(['node','--check'],input=y[i][1],check=True)
with os.fdopen(os.open(dst,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(q)
assert sha(dst.read_bytes())==sha(q)
print(json.dumps(dict(candidate=sha(q),bytes=len(q),changed=changed,both_orders=True,reverse=True)))
