from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);assert src.resolve()!=dst.resolve() and not dst.exists()
a=src.read_bytes();assert hashlib.sha256(a).hexdigest()=='390b38c0b152ac76d0c6da0f4c0f6ae0abfb75b5476419f66c05de1935fe1757'
changes=[(b' },VERIFY_MS);}\n function reportResult(final)',b' },c.confirmedOutcome?VERIFY_MS:Math.max(VERIFY_MS,Number(c.peerReconnectUntil||0)-Date.now()+VERIFY_MS));}\n function reportResult(final)'),(b'c.peerReconnectUntil=Date.now()+g;note(\'peer-reconnecting\'',b'c.peerReconnectUntil=Date.now()+g;if(c.verifyTimer&&!c.confirmedOutcome)armVerifyTimer(c);note(\'peer-reconnecting\''),(b'c.peerReconnectUntil=0;c.lastStateAt=Date.now();dismiss();note(\'peer-rejoined\'',b'c.peerReconnectUntil=0;c.lastStateAt=Date.now();if(c.verifyTimer&&!c.confirmedOutcome)armVerifyTimer(c);dismiss();note(\'peer-rejoined\'')]
b=a
for x,y in changes:assert b.count(x)==1;b=b.replace(x,y,1)
r=b
for x,y in reversed(changes):assert r.count(y)==1;r=r.replace(y,x,1)
assert r==a;dst.write_bytes(b);print(hashlib.sha256(b).hexdigest())
