from pathlib import Path
import hashlib,sys
EXPECTED='297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667'
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()==EXPECTED,'unsupported input hash'
a=raw.index(b'<script id="AFP_MULTIMODE_ONLINE_FOUNDATION_V1">'); b=raw.index(b'</script>',a)+len(b'</script>')
s=raw[a:b]
changes=[
(b'    const onMessage=event=>{',b'    let matchedRoom=null;\n    const onMessage=event=>{'),
(b'        emit(msg.type,msg);\n        window.dispatchEvent','''        if(msg.type==='match_found'&&typeof msg.roomId==='string'&&msg.roomId&&[1,2].includes(Number(msg.seat))){
          if(matchedRoom&&matchedRoom!==msg.roomId)throw new Error('Bağlantı başka bir maç odasına ait.');
          matchedRoom=msg.roomId;
        }
        emit(msg.type,msg);
        window.dispatchEvent'''.encode('utf-8')),
(b'      return c&&c.active&&c.matchId&&!c.resultApplied?String(c.matchId):null;',b'''      return matchedRoom&&window.__AFPOnlineMatchConnection===api&&c&&c.active&&String(c.matchId)===matchedRoom&&!c.resultApplied?matchedRoom:null;'''),
(b'      if(Date.now()>=r.deadline){giveUp(4000,\'reconnect window over\');return;}',b'''      if(matchResumable()!==r.roomId){giveUp(1000,'stale match connection');return;}
      if(Date.now()>=r.deadline){giveUp(4000,'reconnect window over');return;}'''),
(b"ns.addEventListener('open',()=>{if(done||reconnecting!==r)return;try{",b"ns.addEventListener('open',()=>{if(done||reconnecting!==r)return;if(matchResumable()!==r.roomId){giveUp(1000,'stale match connection');return;}try{"),
(b"        if(msg.type==='rejoin_ok'){\n          done=true;",b"        if(msg.type==='rejoin_ok'){\n          if(matchResumable()!==r.roomId){giveUp(1000,'stale match connection');return;}\n          done=true;")]
for old,new in changes:
 assert s.count(old)==1,old
 s=s.replace(old,new,1)
out=raw[:a]+s+raw[b:]
Path(sys.argv[2]).write_bytes(out)
assert raw[:a]+raw[a:b]+out[a+len(s):]==raw
print('input',EXPECTED,'candidate',hashlib.sha256(out).hexdigest(),len(out),'rollback byte equal')
