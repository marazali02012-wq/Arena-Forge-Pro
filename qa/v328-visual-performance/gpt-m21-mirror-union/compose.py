from pathlib import Path
import hashlib,os,sys,re,subprocess,json
sha=lambda s:hashlib.sha256(s).hexdigest()
BASE='1462517642df0c9f2ab71bc4ee191c2956c295e700e60d53f90fcda89cd8e670'
DOT='154b0550d24ffc2ffe0b4aa7b02022aaeb5fe2649e276db8a990d24240d318cf'
DOT_NEXT='b3194a830b75adcec63711c798ef180892caf83aa3f2db382384efd8ed0b0245'
grant=b'const afM21GrantReceipt=new WeakSet();'
mark=b"af285DomeOn(t,'gold');\n    afM21GrantReceipt.add(c);"
mark2=b"af285DomeOn(a,'gold');n++;}"
own=b'  const im=af285DomeImg(u._af285DomeC|0);if(!im)return;'
other=b'      if(v===u||(v._af285DomeC|0)!==1||!(v._af285Dome>0)||v._af285DomeB>0&&elapsed-v._af285DomeB>=.42)continue;'
edits=[(grant,grant+b'''
const afM21DomeReceipts=new WeakMap();
function afM21DomeOn(u){
  af285DomeOn(u,'gold');
  if(u._af285Dome===elapsed&&(u._af285DomeC|0)===1)afM21DomeReceipts.set(u,[u._af285Dome,u.absorbUntil,u._af285DomeM]);
}
function afM21DomeCaptured(u){
  if(!(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed)||(u._af285DomeC|0)!==1)return false;
  const r=afM21DomeReceipts.get(u);
  return !!r&&r[0]===u._af285Dome&&r[1]===u.absorbUntil&&r[2]===u._af285DomeM&&(u.absorb||0)<=r[2];
}'''),(mark,mark.replace(b"af285DomeOn(t,'gold')",b'afM21DomeOn(t)')),(mark2,mark2.replace(b"af285DomeOn(a,'gold')",b'afM21DomeOn(a)')),(own,b'  if(afM21DomeCaptured(u))return;\n'+own),(other,other.replace(b'if(v===u||',b'if(v===u||afM21DomeCaptured(v)||'))]
mirror=(b' const bow=bowKey?muzzlePoint(K,M,[V[0],0,0,V[3],0,0]):null;',b' const bow=bowKey?muzzlePoint(K,M,[Math.abs(V[0]),0,0,V[3],0,0]):null;')
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,a[:80];s=s.replace(a,b,1)
 return s
for idx,(p,dst) in enumerate(zip(sys.argv[1:3],sys.argv[3:5])):
 s=Path(p).read_bytes();assert sha(s)==[DOT,BASE][idx];ops=edits+([mirror] if idx else []);out=apply(s,ops);assert apply(out,[(b,a) for a,b in ops[::-1]])==s
 if not idx:assert sha(out)==DOT_NEXT
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==([33] if not idx else [29,33])
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with os.fdopen(os.open(dst,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(dst).read_bytes())==sha(out)
 print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),anchors=len(ops),changed=changed,reverse=True)))
