from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);assert src.resolve()!=dst.resolve() and not dst.exists()
a=src.read_bytes();assert hashlib.sha256(a).hexdigest()=='b9e558ca1208552e9ee03dc725db41066f3635410c26fff6f5367ef1422bbe13'
old=b"window.addEventListener('afp:trophies-changed',()=>{\n  rankAt.world=rankAt.friends=0;"
new=b"window.addEventListener('afp:trophies-changed',()=>{\n  rankSeq++; // Invalidate an in-flight result from before the trophy change.\n  rankAt.world=rankAt.friends=0;"
assert a.count(old)==1;b=a.replace(old,new,1);assert b.count(new)==1 and b.replace(new,old,1)==a
dst.write_bytes(b);print(hashlib.sha256(b).hexdigest())
