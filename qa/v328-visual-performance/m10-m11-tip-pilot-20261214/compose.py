"""Experimental M10/M11 cached weapon-tip threshold. Preserve bounded scheduler."""
from pathlib import Path
from hashlib import sha256
import sys,re,subprocess,os
BASE='64fbc0db644eefba2d8f538859310cb736f4418ae49be5058a89a80f9726e59d'
s=Path(sys.argv[1]).read_bytes();assert sha256(s).hexdigest()==BASE
edits=[(b' const bowKey=K.name===\'af37_orman_okcu\';',b''' // M10/M11 fast attack: refresh a visibly displaced weapon tip, still within the same bake budget.
 const meleeKey=(K.name==='af37_kizil_duellocu'||K.name==='af37_dovus_ustasi')&&K.name===key.heroType;
 const meleeActive=meleeKey&&!key._afBattleGhost&&(tauPhase!==0||specialPhase!==0||(grip&1)!==0);
 const meleeTip=meleeKey?tipPoint(K,M,[Math.abs(V[0]),0,0,V[3],0,0]):null;
 const meleeTipMismatch=!!(meleeActive&&e&&(!e.meleeTip||Math.hypot(meleeTip[0]-e.meleeTip[0],meleeTip[1]-e.meleeTip[1])>2));
 const bowKey=K.name==='af37_orman_okcu';'''),(b' const changed=!e||bowMismatch||e.hits!==hits',b' const changed=!e||bowMismatch||meleeTipMismatch||e.hits!==hits'),(b'     if(bowKey){e.bow=bow;e.bowActive=!!st?.P?.m03Grip;}',b'     if(bowKey){e.bow=bow;e.bowActive=!!st?.P?.m03Grip;}\n     if(meleeKey)e.meleeTip=meleeTip;')]
q=s
for a,b in edits:assert q.count(a)==1;q=q.replace(a,b,1)
r=q
for a,b in reversed(edits):assert r.count(b)==1;r=r.replace(b,a,1)
assert r==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in [s,q]];assert len(a)==len(b)==116
changed=[i for i,(u,v) in enumerate(zip(a,b)) if u[1]!=v[1]];assert changed==[29]
subprocess.run(['node','--check'],input=b[29][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(q)
assert Path(sys.argv[2]).read_bytes()==q
print(sha256(q).hexdigest(),len(q),changed,'rollback PASS')
