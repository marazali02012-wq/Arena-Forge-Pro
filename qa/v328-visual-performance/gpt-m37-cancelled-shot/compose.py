from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='7c50bce74584ee0898aa942c7b04491dc19e29e128c3396619d4387ac0c32633'
a=b'const af310RamLabelOwners=new WeakMap();'
b=b'    return f.t0+f.life>elapsed&&(!bond||afA09GlyphLive(f,bond));'
c=b"    if(e.at==='body'){AFP298_BODYFX.set(u,f);"
d=b'AF285_VFX.sheetfx = function (f, p) {'
edits=[(a,a+b'''\nconst afM37ShotOwner=new WeakMap();
function afM37ShotLive(f){
  const r=afM37ShotOwner.get(f);
  return !r||r.cast.done||(r.caster.hp>0&&r.caster._af285C===r.cast&&units.includes(r.caster));
}'''),(b,b.replace(b'&&(!bond',b'&&afM37ShotLive(f)&&(!bond')),(c,b"    if(u.heroType==='afn_el_arabali_topcu'&&e.s===10&&when==='cast'&&c)afM37ShotOwner.set(f,{caster:u,cast:c});\n"+c),(d,d+b'\n  if(!afM37ShotLive(f))return;')]
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,a[:90];s=s.replace(a,b,1)
 return s
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
out=apply(s,edits);assert apply(out,[(b,a) for a,b in edits[::-1]])==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
x,y=[list(re.finditer(pat,k,re.I|re.S)) for k in [s,out]];assert len(x)==len(y)==116
changed=[i for i,(a,b) in enumerate(zip(x,y)) if a[1]!=b[1]];assert changed==[33]
subprocess.run(['node','--check'],input=y[33][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),changed=changed,reverse=True)))
