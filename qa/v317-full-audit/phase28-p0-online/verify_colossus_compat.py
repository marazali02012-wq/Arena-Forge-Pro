#!/usr/bin/env python3
"""Read-only compatibility boundary for Phase28 P0 Colossus 2v2; no network or traffic."""
import hashlib,json,mmap,re,subprocess,sys
from pathlib import Path
release,server,roster,relay=map(Path,sys.argv[1:5])
RELEASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
SERVER='6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a'
ROSTER='7e68c2e6dce7d5ff80efbd20506484ead27ef67779a0fd726f1653476ffa07ee'
RELAY='7451c2e1aca8f18ec6001778199565c96b35d64466b08dce2eb594a4aaf49311'
def expect(path,sha):
 data=path.read_bytes()
 assert hashlib.sha256(data).hexdigest()==sha,(path,sha)
 return data
with release.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as data:
 assert hashlib.sha256(data).hexdigest()==RELEASE
 assert re.search(rb'API\.connect\(id,\{partySize:2,tournamentMatchId:',data)
 assert data.find(b"c.seat=Number(seat)===2?2:1")>=0
 assert not re.search(rb'partySize\s*:\s*4',data)
 q=data.find(b'const timeoutWithColossus')
 assert q>=0 and data.find(b's.score.ally',q,q+1000)>=0 and data.find(b's.score.enemy',q,q+1000)>=0
s=expect(server,SERVER)
assert b'const ALLOWED_PARTY_SIZES = new Set([2])' in s
assert b"const BATTLE_MODES = new Set(['arena', 'secret', 'dark', 'flag'])" in s
assert b"message.type !== 'hello' && message.type !== 'rejoin'" in s
old=expect(roster,ROSTER)
wire=expect(relay,RELAY)
assert b"const id=req.url.slice(4)" in wire and b"kind:'queued'" in wire
assert b"'127.0.0.1'" in wire and b"input:process.stdin" in wire
result=subprocess.check_output(['node','-e',r"""
const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const m={exports:{}};vm.runInNewContext(JSON.parse(fs.readFileSync(0,'utf8')),{module:m});
const room=m.exports.createFourSeatRoom(), id=['local-a','local-b','local-c','local-d'];
const players=id.map(x=>room.join(x));
assert.deepEqual(players.map(x=>x.seat),[1,2,3,4]);
assert.deepEqual(players.map(x=>x.team),['A','B','A','B']);
for(let i=0;i<3;i++) assert.equal(room.ready(id[i],players[i].generation).phase,'lobby');
assert.equal(room.ready(id[3],players[3].generation).phase,'started');
assert.equal(room.disconnect(id[2],players[2].generation).ok,true);
const back=room.reconnect(id[2],players[2].generation);
assert.equal(back.seat,3);assert.equal(back.team,'A');assert.equal(back.phase,'started');
console.log(JSON.stringify({seats:players.map(x=>[x.seat,x.team]),fourReadyRequired:true,reconnect:[back.seat,back.team]}));
"""],input=json.dumps(old.decode()),text=True)
print(json.dumps({'exactRelease':RELEASE,'normalLocalServer':SERVER,'historicalRoster':ROSTER,'historicalRelay':RELAY,'historicalRosterControlled':json.loads(result),'exactRuntime2v2':'blocked: release client and normal server only support two seats here; old relay is not a compatible client/server adapter','reusedReleaseGameplay':False,'ranNetwork':False},ensure_ascii=False,indent=2))
