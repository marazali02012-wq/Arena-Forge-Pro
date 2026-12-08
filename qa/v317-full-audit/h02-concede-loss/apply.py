"""Record a settled Arena concede exactly once, in the existing receipt save."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()=='76f12576e9a98ad276d4dd9222a79705113564c778b3e72c7c51adb5c4153bb3'
tag=b'<script id="AFP_ONLINE_RESULT_SYNC_V36068">'
assert data.count(tag)==1
prefix,rest=data.split(tag)
script,suffix=rest.split(b'</script>',1)
def replace(a,b):
    global script
    assert script.count(a)==1,a
    script=script.replace(a,b)
replace(b"  const old=profile.trophies,settled=profile.afpSettledOnlineMatchesV1;\n  if(Array.isArray(settled)&&settled.includes(c.matchId))return false;",b"""  const old=profile.trophies,settled=profile.afpSettledOnlineMatchesV1;
  const oldLog=profile.af328,recordArenaLoss=c.modeId==='arena';
  if(Array.isArray(settled)&&settled.includes(c.matchId))return false;
  if(recordArenaLoss){
    // Keep the receipt, concede history and counters in one persisted write.
    // Do not call progression or weekly quest handlers for an early exit.
    const log=oldLog&&typeof oldLog==='object'&&!Array.isArray(oldLog)?oldLog:{};
    const stats=log.stats&&typeof log.stats==='object'?log.stats:{};
    const count=k=>Math.max(0,Math.floor(Number(stats[k])||0));
    const entry={t:Date.now(),mode:'arena',res:'L',forfeit:true,
      sec:Math.max(0,Math.floor(Number(c.concedeElapsed)||0)),
      cups:x.delta,mvp:null,kills:0,portals:0,lost:0,ot:false,cmd:null,enemy:null,floor:null};
    profile.af328={...log,stats:{...stats,battles:count('battles')+1,losses:count('losses')+1},
      history:[entry,...(Array.isArray(log.history)?log.history:[])].slice(0,15)};
  }""")
replace(b"    profile.trophies=old;\n    if(settled===undefined)",b"""    profile.trophies=old;
    if(recordArenaLoss){if(oldLog===undefined)delete profile.af328;else profile.af328=oldLog;}
    if(settled===undefined)""")
replace(b"  c.resultApplied=true;c.conceded=true;stopTimers(c);",b"  c.concedeElapsed=typeof elapsed==='number'&&Number.isFinite(elapsed)?elapsed:0;\n  c.resultApplied=true;c.conceded=true;stopTimers(c);")
data=prefix+tag+script+b'</script>'+suffix
dst.write_bytes(data)
print(hashlib.sha256(data).hexdigest())
