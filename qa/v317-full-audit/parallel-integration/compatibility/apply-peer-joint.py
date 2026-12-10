from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='b8ed48528f1a324ff84725821c5227c8d2640b021caaba4f13fa8563b7a7fb1c'
s=raw.decode(); edits=[]
def e(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b,1); edits.append((a,b))
e('''function af36FillHands(){
 let changed=false;
 while(af264AllyDraws.length&&af264AllyDraws[0]<=elapsed){af264AllyDraws.shift();drawBattleCard();changed=true;}
 if(changed)renderBattleRoster();
 while(af329?.drawAt?.length&&af329.drawAt[0]<=elapsed){af329.drawAt.shift();af329Draw();}
}''','''function af36FillAllyHand(){
 let changed=false;
 while(af264AllyDraws.length&&af264AllyDraws[0]<=elapsed){af264AllyDraws.shift();drawBattleCard();changed=true;}
 if(changed)renderBattleRoster();
}
function af36FillHands(){
 af36FillAllyHand();
 while(af329?.drawAt?.length&&af329.drawAt[0]<=elapsed){af329.drawAt.shift();af329Draw();}
}''')
e('''    // Snapshot followers do not run the host's per-second hand refresh.
    if(gold!==localGold)try{updateBattleRosterLive();}catch(_){}''','''    // Keep the follower's own deck cycling on accepted host time; do not advance opponent AI or spend energy here.
    try{af36FillAllyHand();}catch(_){}
    if(gold!==localGold)try{updateBattleRosterLive();}catch(_){}''')
undo=s
for a,b in reversed(edits):
 assert undo.count(b)==1
 undo=undo.replace(b,a,1)
assert undo.encode()==raw
data=s.encode()
with Path(sys.argv[2]).open('xb') as out:out.write(data)
print(hashlib.sha256(data).hexdigest())
