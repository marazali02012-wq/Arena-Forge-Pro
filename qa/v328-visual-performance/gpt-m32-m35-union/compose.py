from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='b6a2d0da5e45dc691386665844347761f42b55096ebb28569f2400eedf3e60ef'
# M32's local marker must obey the same captive visibility rule as drawHero.
a=b'if(t&&t.hp>0&&t._af285MarkUntil>elapsed&&t._af285MarkUntil===f.t0+f.life&&owner?.team===f.team&&owner.heroType===f.card)return draw(f,p);'
b=a.replace(b't.hp>0&&',b't.hp>0&&!t._afp177CaptiveBy&&!(t._afp177CaptiveUntil>elapsed)&&')
# M35: do not confuse a rejected hit with a shield-absorbed contact.
c=b"    af327DealDamage(t,u.atk*1.05,{team:u.team,source:u,key:u.heroType,kind:'af285Pierce',color:'#ffe2a1'});\n    af285Effect(u,'ability_burst',t.x,.28,3,.45);"
d=b"    const shield=t.absorbUntil>elapsed?t.absorb||0:0,ice=t._af264IceUntil>elapsed?t._af264Ice||0:0;\n    const dealt=af327DealDamage(t,u.atk*1.05,{team:u.team,source:u,key:u.heroType,kind:'af285Pierce',color:'#ffe2a1'});\n    if(dealt>0||(t.absorb||0)<shield||(t._af264Ice||0)<ice)af285Effect(u,'ability_burst',t.x,.28,3,.45);"
edits=[(a,b),(c,d)]
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
 return s
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
subprocess.run(['node','--check'],input=b[33][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),anchors=2,changed=changed,reverse=True)))
