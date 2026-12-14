"""Isolated M06 render-only snapshot receipt, exact V328 53-minion candidate.
Never changes combat, HP-only landing decision or live server. Optional numeric field;
legacy snapshots fail closed. Private HTML must not enter Git.
"""
from pathlib import Path
import hashlib, os, re, subprocess,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='4f4d1a7d9e0ddc23727419274d5de006d20a8d5cea571d2b98cc3a150688d353'
a=b'const afM06LandCast=new WeakMap();'
b=a+b'''
const afM06PeerLand=new WeakMap();
function afM06LandingVisible(u){
  if(u._af285C&&afM06LandCast.get(u)===u._af285C)return true;
  const r=afM06PeerLand.get(u);
  return !!r&&u._af285S===3&&r.n===u._af285N&&r.a===u._af285A&&r.b===u._af285B;
}'''
c=b'   if(d.m===6&&phase===3&&(!u._af285C||afM06LandCast.get(u)!==u._af285C))return null;'
d=b'   if(d.m===6&&phase===3&&!afM06LandingVisible(u))return null;'
e=b'      // Read-only formation identity for the second client\'s archer art; not a combat group.'
f=b'''      // Only the authority's current confirmed HP-hit recovery may carry the landing receipt.
      if(item.type==='afn_bulut_dalgici'&&u._af285S===3&&u._af285C&&afM06LandCast.get(u)===u._af285C&&Number.isSafeInteger(u._af285N)&&u._af285N>0)
        item.afM06LandSeq=u._af285N;
'''+e
g=b"      u.af310BowGroup=u.heroType==='af37_orman_okcu'&&raw._af214GroupMember===true&&"
h=b'''      // Clear every accepted unit update; old or absent receipts never carry over.
      afM06PeerLand.delete(u);
      if(u.heroType==='afn_bulut_dalgici'&&raw._af285S===3&&Number.isSafeInteger(raw.afM06LandSeq)&&raw.afM06LandSeq>0&&raw.afM06LandSeq===raw._af285N&&
         Number.isFinite(raw._af285A)&&Number.isFinite(raw._af285B)&&raw._af285B>raw._af285A&&raw._af285B-raw._af285A<=.31&&
         Number.isFinite(snapshot.elapsed)&&snapshot.elapsed>=raw._af285A&&snapshot.elapsed<=raw._af285B+.03)
        afM06PeerLand.set(u,{n:raw._af285N,a:raw._af285A,b:raw._af285B});
'''+g
EDITS=[(a,b),(c,d),(e,f),(g,h)]
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 return s
if __name__=='__main__':
 s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
 out=apply(s,EDITS);assert apply(out,[(b,a) for a,b in EDITS[::-1]])==s
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 x,y=[list(re.finditer(pat,v,re.I|re.S)) for v in [s,out]];assert len(x)==len(y)==116
 changed=[i for i,(a,b) in enumerate(zip(x,y)) if a[1]!=b[1]]
 for i in changed:subprocess.run(['node','--check'],input=y[i][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
 print(sha(out),len(out),'scripts',changed,'exact rollback PASS')
