from pathlib import Path
import base64,sys
source,out=map(Path,sys.argv[1:])
s=source.read_bytes()
asset=base64.b64encode(Path(__file__).with_name('needle.webp').read_bytes())
assert s.count(asset)==1
out.write_bytes(s.replace(asset,b'AAAA',1))
