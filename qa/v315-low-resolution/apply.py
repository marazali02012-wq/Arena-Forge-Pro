from pathlib import Path
import hashlib, sys
src,out=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="5b349c25ea66fa10a1c2674cc894f0e33e772df7be889b282749c6bc5f838230"
marker=b"  DPR=(typeof AF321!=='undefined')?AF321.preferredDPR():Math.min(window.devicePixelRatio||1,LOW_POWER_DEVICE?1.0:1.65);"
patch=marker+b"\n  if(af274Settings.lowGraphics===true)DPR=Math.min(DPR,1.25); // Explicit low-graphics preference only."
assert raw.count(marker)==1
patched=raw.replace(marker,patch,1)
assert patched.replace(patch,marker,1)==raw
out.write_bytes(patched)
print(hashlib.sha256(patched).hexdigest())
