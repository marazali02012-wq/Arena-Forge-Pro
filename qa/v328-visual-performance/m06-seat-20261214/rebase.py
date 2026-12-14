"""Rebase the isolated M06 receipt onto the exact M08 common source, not a release."""
from pathlib import Path
import importlib.util,os,re,subprocess,sys
# Usage: rebase.py RECEIPT_RECIPE OLD_53 M06_TRIAL COMMON_54 NEW_PRIVATE_HTML
recipe,old,trial,base,out=map(Path,sys.argv[1:6]);sp=importlib.util.spec_from_file_location('receipt',recipe);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
a,b,c=(p.read_bytes() for p in [old,trial,base]);assert [m.sha(x) for x in [a,b,c]]==['4f4d1a7d9e0ddc23727419274d5de006d20a8d5cea571d2b98cc3a150688d353','69df2649c6056eab1e7aadd7f5a8b43ad370a57b5bfaaf516c90761c0b1da6b3','4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337']
assert m.apply(a,m.EDITS)==b
q=m.apply(c,m.EDITS);assert m.apply(q,[(z,x) for x,z in m.EDITS[::-1]])==c
pin='9367c473c8c409fd8505c7d85a4520e9b4c50732d7d2ccc7d22ef99733b3c618';assert m.sha(q)==pin
pat=rb'<script\b[^>]*>(.*?)</script\s*>';x,y=[list(re.finditer(pat,v,re.I|re.S)) for v in [c,q]];assert len(x)==len(y)==116
changed=[i for i,(j,k) in enumerate(zip(x,y)) if j[1]!=k[1]];assert changed==[32,33]
for i in changed:subprocess.run(['node','--check'],input=y[i][1],check=True)
with os.fdopen(os.open(out,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(q)
assert m.sha(out.read_bytes())==pin
print(pin,len(q),changed,'exact reverse')
