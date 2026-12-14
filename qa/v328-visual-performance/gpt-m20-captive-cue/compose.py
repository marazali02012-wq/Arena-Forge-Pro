from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='86885436d9c1a619c8a9c46d63284b6db12c6689f04bb098eff65f75841bba0f'
a=b'AF285_CUE.ember_gather=function(u,p){'
b=a+b'\n  if(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed)return;'
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE and s.count(a)==1
out=s.replace(a,b,1);assert out.count(b)==1 and out.replace(b,a,1)==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
x,y=[list(re.finditer(pat,k,re.I|re.S)) for k in [s,out]];assert len(x)==len(y)==116
changed=[i for i,(p,q) in enumerate(zip(x,y)) if p[1]!=q[1]];assert changed==[33]
subprocess.run(['node','--check'],input=y[33][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),changed=changed,reverse=True)))
