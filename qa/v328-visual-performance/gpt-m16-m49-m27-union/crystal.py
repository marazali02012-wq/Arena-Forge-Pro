from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='cf1fcd0d0623078b26b55b88be6a8a02b296aad0debcd92d31f967070044f944'
old=b'AF285_DEFS.af37_kristal_golem={'
new=b'''const afM27DomeReceipt=new WeakMap();
AF285_DEFS.af37_kristal_golem={'''
cast=b'    af285BoneWall(u,Math.ceil(u.maxHp*.24),3.5);\n    u._af285CrystalUntil=elapsed+3.5;'
receipt=cast+b'\n    if(u._af285Dome===elapsed&&(u._af285DomeC|0)===2)afM27DomeReceipt.set(u,{at:u._af285Dome,until:u.absorbUntil,amount:u._af285DomeM});'
anchor=b'  if(afM21DomeCaptured(u))return;'
guard=anchor+b'''
  if(u.heroType==='af37_kristal_golem'&&(u._af285DomeC|0)===2&&(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed)){
    const r=afM27DomeReceipt.get(u);
    if(r&&r.at===u._af285Dome&&r.until===u.absorbUntil&&r.amount===u._af285DomeM&&(u.absorb||0)<=r.amount)return;
  }'''
edits=[(old,new),(cast,receipt),(anchor,guard)]
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1,a[:80];s=s.replace(a,b,1)
 return s
out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
subprocess.run(['node','--check'],input=b[33][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),anchors=3,changed=changed,reverse=True)))
