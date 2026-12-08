from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()=='35afa5ec12af83cc28e994d81d82bf4b6fb154d78982e16ea50b280528b77343'
assert not dst.exists() and src.resolve()!=dst.resolve()
prior=b"if(mp)mp.textContent=af35MatchKind==='dark'?'"+'◉ KARANLIK GEÇİT'.encode()+b"':'"+'▣ GİZLİ BÖLGE · GÖLGE YOLU '.encode()+b"'+(st+1)+'/3';"
later=prior+"const compact=$('enemyDifficultyLabel');if(compact)compact.textContent=af35MatchKind==='dark'?'KARANLIK GEÇİT':'GİZLİ BÖLGE';".encode()
assert data.count(prior)==1
patched=data.replace(prior,later,1)
assert len(patched)-len(data)==len(later)-len(prior) and patched.replace(later,prior,1)==data
with dst.open('xb') as f:f.write(patched)
print(hashlib.sha256(patched).hexdigest())
