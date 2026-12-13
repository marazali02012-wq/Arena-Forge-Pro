"""QA only: bind Echo settlement to the live run's synchronous finish, retain duplicate response."""
from pathlib import Path
import hashlib,sys
BASE='d18f913e9a96bbe43cbdb2d39417048aced1b3c7404912c3ad71b30a5312cc82'
OLD="   if(playing||gameMode==='boss'&&window.__AFPColossusPvEContext?.active)return {ok:false,reason:'other-battle-active'};"
NEW=OLD+"\n   if(profile.afpEchoV1?.lastRunId===id)return {ok:false,duplicate:true,reason:'already-settled'};\n   if(gameMode!=='echo'||!af203Run?.active||af203Run.token!==id||(win===true&&!af203Run.bossDefeated))return {ok:false,reason:'inactive-run'};"
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode();assert s.count(OLD)==1 and NEW not in s
 x=s.replace(OLD,NEW);assert x.replace(NEW,OLD).encode()==raw
 return x.encode()
if __name__=='__main__':
 x=apply(Path(sys.argv[1]).read_bytes());p=Path(sys.argv[2]);assert not p.exists();p.write_bytes(x);print(len(x),hashlib.sha256(x).hexdigest())
