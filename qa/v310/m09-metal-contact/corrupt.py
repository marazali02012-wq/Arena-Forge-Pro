from pathlib import Path
import base64,sys
src,dest=map(Path,sys.argv[1:]);a=base64.b64encode(Path(__file__).with_name('metal.webp').read_bytes())
s=src.read_bytes();assert s.count(a)==1
dest.write_bytes(s.replace(a,b'AAAA',1))
