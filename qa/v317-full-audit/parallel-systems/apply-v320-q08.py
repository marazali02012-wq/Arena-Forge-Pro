"""Byte-safe application of the isolated V320 result-guide presentation patch."""
import hashlib,sys
from pathlib import Path
BASE='205362b2842ffef77a902a3356b0f8d413528ff30bb37c373d4b4268ed7e1ddc'
base, patch, out=map(Path,sys.argv[1:])
raw=base.read_bytes(); assert hashlib.sha256(raw).hexdigest()==BASE
marker=b'</body>'
assert raw.count(marker)==1 and b'afpQ08ResultGuideCss' not in raw
js=patch.read_bytes()
assert b'</script>' not in js
insert=b'<script id="AFP_V320_Q08_RESULT_GUIDE">\n'+js+b'\n</script>\n'
candidate=raw.replace(marker,insert+marker,1)
assert candidate.replace(insert,b'',1)==raw
with out.open('xb') as f:f.write(candidate)
print(hashlib.sha256(candidate).hexdigest())
