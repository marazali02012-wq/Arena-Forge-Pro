from pathlib import Path
import hashlib,sys
s,probe,output=map(Path,sys.argv[1:])
raw=s.read_bytes()
sha='1a9991638ddc1802f6105fa6137f207ea3d8da96c3dc87777f4cafb8a3c85771'
assert hashlib.sha256(raw).hexdigest()==sha
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
a=probe.read_bytes()
assert raw.count(marker)==1 and a not in raw
generated=raw.replace(marker,a+b'\n'+marker)
assert generated.replace(a+b'\n'+marker,marker)==raw
output.write_bytes(generated)
print(hashlib.sha256(generated).hexdigest())
