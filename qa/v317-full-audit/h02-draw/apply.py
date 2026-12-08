"""Mirror the existing Arena clock from the already accepted host snapshot."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='256c06a6432622f8907e89c71876974b161c770eae0b22eb26a2b2bcee98350e'
old=b'    elapsed=clamp(snapshot.elapsed,0,1800,elapsed);if(seq)ctx.lastAppliedSnapshot=seq;'
new=b'''    elapsed=clamp(snapshot.elapsed,0,1800,elapsed);
    // An active Arena snapshot beyond regulation means the host entered overtime.
    // The finishing snapshot cannot start overtime by itself.
    if(ctx.modeId==='arena'&&AF327_OT>0&&!snapshot.final)af327OTOn=elapsed>MATCH_DURATION;
    if(seq)ctx.lastAppliedSnapshot=seq;'''
assert raw.count(old)==1
raw=raw.replace(old,new)
dst.write_bytes(raw)
print(hashlib.sha256(raw).hexdigest())
