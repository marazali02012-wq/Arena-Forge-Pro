from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='39fd2be8a58f41a94e78d686ef32d0a2a94a49af216c6f592ca810e9083b6145'
old=b"  } /* 3.60.86: replay cancellation always leaves a usable home screen */\n  if(af36IsCustom(af36Run.lastMode))"
new=b"  } /* 3.60.86: replay cancellation always leaves a usable home screen */\n  // PvE uses this result action directly, bypassing the legacy menu button.\n  afBatchBitmapPool?.releaseReady();\n  if(af36IsCustom(af36Run.lastMode))"
assert src.count(old)==1
out=src.replace(old,new)
assert out.replace(new,old)==src
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest())
