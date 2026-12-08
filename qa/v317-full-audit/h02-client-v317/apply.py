"""Refresh the existing home trophy display after the match receipt commits."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:])
data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()=='54025e57e5bb647e29f7d74cfe2e37bba028cfa68120193c437afae3aac438e4'
anchor=b" window.addEventListener('afart:change',refresh);window.addEventListener('afpSupabaseSessionChanged',()=>{resetHomeGlow();refresh();});"
assert data.count(anchor)==1
data=data.replace(anchor,anchor+b"\n // Home is rendered in a shadow root; the classic trophy counters cannot update it.\n window.addEventListener('afp:trophies-changed',refresh);")
dst.write_bytes(data)
print(hashlib.sha256(data).hexdigest())
