from pathlib import Path
import hashlib, sys
EXPECTED='68ac6e82f70da92b39e9d49f9c386a0d2945e76a853419a2816c4c60d914b151'
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()==EXPECTED,'unsupported input hash'
a=raw.index(b'<script id="AFP_MULTIMODE_ONLINE_FOUNDATION_V1">'); b=raw.index(b'</script>',a)
s=raw[a:b]
edits=[
(b'    let matchedRoom=null;',b'    let matchedRoom=null,matchedSeat=null;'),
(b"          if(matchedRoom&&matchedRoom!==msg.roomId)throw new Error('Ba",b"          if(matchedRoom&&(matchedRoom!==msg.roomId||matchedSeat!==Number(msg.seat)))throw new Error('Ba"),
(b'          matchedRoom=msg.roomId;',b'          matchedRoom=msg.roomId;matchedSeat=Number(msg.seat);'),
(b"          if(matchResumable()!==r.roomId){giveUp(1000,'stale match connection');return;}\n          done=true;",b"          if(matchResumable()!==r.roomId){giveUp(1000,'stale match connection');return;}\n          // Reject a contradictory acknowledgement; retry within the existing deadline.\n          if((msg.roomId!==undefined&&msg.roomId!==r.roomId)||(msg.seat!==undefined&&Number(msg.seat)!==matchedSeat)){retry();return;}\n          done=true;")]
for old,new in edits:
 assert s.count(old)==1,old
 s=s.replace(old,new,1)
out=raw[:a]+s+raw[b:]
rev=s
for old,new in reversed(edits):
 assert rev.count(new)==1,new
 rev=rev.replace(new,old,1)
assert raw[:a]+rev+raw[b:]==raw
with Path(sys.argv[2]).open('xb') as f: f.write(out)
print(hashlib.sha256(out).hexdigest(),len(out),'rollback exact')
