import hashlib,sys
from pathlib import Path
a,b=map(Path,sys.argv[1:])
raw=a.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895'
marker=b'html.afx369:not(#_1):not(#_2):not(#_3) #end.af39-res .af39-ttl{font-size:clamp(24px,9.5vh,40px)!important;line-height:1.06!important;margin:2px 0 0!important;white-space:nowrap!important;}'
change=b'\n html.afx369:not(#_1):not(#_2):not(#_3) #end.af39-res.af39-draw .af39-ttl{font-size:clamp(15px,2.65vw,23px)!important;letter-spacing:.01em;}'
assert raw.count(marker)==1
raw=raw.replace(marker,marker+change)
b.write_bytes(raw)
print(hashlib.sha256(raw).hexdigest())
