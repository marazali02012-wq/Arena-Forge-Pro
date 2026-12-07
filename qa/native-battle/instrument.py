from pathlib import Path
import hashlib,sys
s,probe,output=map(Path,sys.argv[1:])
raw=s.read_bytes()
sha='080766af18f6946d2aa83358166610a353776f6d0f97cfd69b9f4d3eb6b2c27d'
assert hashlib.sha256(raw).hexdigest()==sha
marker=b'})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">'
a=probe.read_bytes()
assert raw.count(marker)==1 and a not in raw
generated=raw.replace(marker,a+b'\n'+marker)
assert generated.replace(a+b'\n'+marker,marker)==raw
output.write_bytes(generated)
print(hashlib.sha256(generated).hexdigest())
