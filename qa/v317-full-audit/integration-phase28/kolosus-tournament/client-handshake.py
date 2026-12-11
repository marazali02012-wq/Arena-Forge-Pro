"""Exact22-only Kolosus tournament match ID transport; isolated candidate."""
from pathlib import Path
import hashlib,re,subprocess,sys
H=lambda b: hashlib.sha256(b).hexdigest()
base=Path(sys.argv[1]).read_bytes()
assert H(base)=='0f1c40e0ea5d2792554a18266a26d2dafb9b5838802feb0ba747ba85751f2484'
old=b"...(modeId==='lhs'?{tournamentMatchId:String(options.tournamentMatchId||'')}: {})"
new=b"...((modeId==='lhs'||(modeId==='colossus'&&options.tournamentMatchId))?{tournamentMatchId:String(options.tournamentMatchId||'')}: {})"
assert base.count(old)==1 and new not in base
out=base.replace(old,new,1)
assert out.count(new)==1 and out.replace(new,old,1)==base
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=re.findall(pat,base,re.S|re.I),re.findall(pat,out,re.S|re.I)
assert len(a)==len(b)
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
assert len(changed)==1
subprocess.run(['node','--check'],input=b[changed[0]],check=True)
with Path(sys.argv[2]).open('xb') as f:f.write(out)
print('SHA256',H(out),'bytes',len(out),'changed script',changed,'reverse exact, syntax PASS')
