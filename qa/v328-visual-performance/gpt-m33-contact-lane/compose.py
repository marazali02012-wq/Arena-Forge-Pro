from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='26c459a44d57793c58bd4342c880b12fba5298360187095ab5b8a197649ded91'
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
start=s.index(b'AF285_DEFS.af37_arbaletci={');end=s.index(b'\n};',start)+3
block=s[start:end]
edits=[(b'const pos=t.x,shield=',b'const pos=t.x,lane=t.lane,shield='),(b'return {pos,contact:',b'return {pos,lane,contact:'),(b"{x0:r.contact?r.pos:t1.x,life:.4,b:+r.contact}",b"{lane:r.contact?r.lane:u.lane,x0:r.contact?r.pos:t1.x,life:.4,b:+r.contact}"),(b"{x0:r.contact?r.pos:t2.x,life:.45,a:1,b:+r.contact}",b"{lane:r.contact?r.lane:u.lane,x0:r.contact?r.pos:t2.x,life:.45,a:1,b:+r.contact}")]
def apply(b,ops):
 for x,y in ops:
  assert b.count(x)==1,x
  b=b.replace(x,y,1)
 return b
new=apply(block,edits);assert apply(new,[(y,x) for x,y in edits[::-1]])==block
out=s[:start]+new+s[end:];assert out[:start]+block+out[start+len(new):]==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
subprocess.run(['node','--check'],input=b[33][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),changed=changed,reverse=True)))
