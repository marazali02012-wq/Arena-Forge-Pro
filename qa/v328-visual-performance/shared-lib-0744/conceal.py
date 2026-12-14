"""Test-only refinement: never attach a locally owned ring to a hidden hostile body."""
from pathlib import Path
import hashlib,re,subprocess,sys
raw=Path(sys.argv[1]).read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(raw)=='06f223c828035ffdb4fa9376f254490550ab231ac82a43fa4e9d53b2507a1f52'
before=b'if(healOwner&&(!units.includes(healOwner)||healOwner.hp<=0||healOwner.lane!==f.lane||healOwner.team!==f.team||healOwner._afp177CaptiveBy||afp179IsBuried(healOwner)))return;'
after=before.replace(b'afp179IsBuried(healOwner)))',b"afp179IsBuried(healOwner)||af264Buried(healOwner)||(healOwner._afp177CaptiveUntil||0)>elapsed||(playing&&healOwner.team==='enemy'&&af264Hidden(healOwner))))")
assert raw.count(before)==1
x=raw.replace(before,after,1)
assert x.count(after)==1 and x.replace(after,before,1)==raw
if '--stdout' in sys.argv:
 sys.stdout.buffer.write(x)
else:
 results=[m[1] for m in re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',x,re.I|re.S) if after in m[1]]
 assert len(results)==1
 subprocess.run(['node','--check'],input=results[0],check=True)
 print(sha(x),sha(results[0]),len(x))
