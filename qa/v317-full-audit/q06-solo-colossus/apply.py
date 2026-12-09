from pathlib import Path
from hashlib import sha256
import sys
src=Path(sys.argv[1]).read_bytes()
assert sha256(src).hexdigest()=='731240edabe68fce576dc0aec8abe9169eddb5556c50bf1f9f168fbfbbdb6b78'
old="showNotice('KADİM DEV · YER SARSINTISI!');".encode()
new="showNotice(boss._afpBossArtKey==='colossus.stone_golem'?'TAŞ KOLOSUS · YER SARSINTISI!':'KADİM DEV · YER SARSINTISI!');".encode()
assert src.count(old)==1
out=src.replace(old,new)
assert out.count(new)==1 and out.replace(new,old)==src
Path(sys.argv[2]).write_bytes(out)
print(sha256(out).hexdigest())
