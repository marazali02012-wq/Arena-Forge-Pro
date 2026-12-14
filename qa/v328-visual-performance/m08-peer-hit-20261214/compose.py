"""M08 only: bind confirmed impact art to the actual hit owner; ownerless peer uses wire point."""
from pathlib import Path
import hashlib,os,re,subprocess,sys,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='4f4d1a7d9e0ddc23727419274d5de006d20a8d5cea571d2b98cc3a150688d353'
a=b'AF285_DEFS.af37_golge_suikastci={'
b=b'    if(dealt>0||(t.absorb||0)<absorb||(t._af264Ice||0)<ice)af285LibEmit(u,\'fx_shadow_strike\',t.x,t.lane,.55,3,8,1.45);'
c=b'  const pos=counter?(followCounter?af285Pos(attacker):c):'
edits=[(a,b'const afM08HitOwner=new WeakMap();\n'+a),(b,b'''    if(dealt>0||(t.absorb||0)<absorb||(t._af264Ice||0)<ice){
      const f=af285LibEmit(u,'fx_shadow_strike',t.x,t.lane,.55,3,8,1.45);
      if(f)afM08HitOwner.set(f,t);
    }'''),(c,b'''  const m08=f.card==='af37_golge_suikastci'&&name==='fx_shadow_strike'&&from===3&&to===8;
  const m08Owner=m08?afM08HitOwner.get(f):null;
  const followM08=m08Owner&&m08Owner.team!==f.team&&m08Owner.lane===f.lane&&units.includes(m08Owner)&&af285Hittable(m08Owner)&&Math.abs(m08Owner.x-f.x0)<.012;
  const pos=m08?(followM08?af285Pos(m08Owner):c):counter?(followCounter?af285Pos(attacker):c):''')]
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b,1)
 return s
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,k,re.I|re.S)) for k in [s,out]];assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
subprocess.run(['node','--check'],input=b[33][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),changed=changed,anchors=len(edits),reverse=True)))
