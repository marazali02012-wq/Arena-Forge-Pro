"""M59 only: preserve canonical foot history across sustained viewport change."""
from pathlib import Path
import hashlib,sys,os,re,subprocess
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='a1f859a00693697463e48dfec002fa7b6a09c864d8a190cbbd4c886d035d7bdf'
a=b'   st.walkAt = moving ? now : null;\n   if (!afFLStep(st, type, x, px, facing, moving) && moving)'
b=b'''   // M59: rebase the prior world point to the current viewport, not a new stride.
   // The existing same-tick alternate paint uses a temporary state above.
   if(type==='afn_zincir_kiran'){
     if(st.lane===u.lane&&Number.isFinite(st.m59Proj)&&Number.isFinite(st.flX))st.flX+=laneX(st.x)-st.m59Proj;
     st.m59Proj=laneX(u.x);
   }
'''+a
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE and s.count(a)==1
out=s.replace(a,b,1);assert out.count(b)==1 and out.replace(b,a,1)==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>';x,y=[list(re.finditer(pat,v,re.I|re.S)) for v in [s,out]];assert len(x)==len(y)==116
changed=[i for i,(p,q) in enumerate(zip(x,y)) if p[1]!=q[1]];assert len(changed)==1
for i in changed:subprocess.run(['node','--check'],input=y[i][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(sha(out),len(out),changed,'exact reverse PASS')
