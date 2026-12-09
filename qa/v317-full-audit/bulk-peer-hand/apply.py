from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a'
s=raw.decode()
def e(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b,1)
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
data=s.encode()
Path(sys.argv[2]).write_bytes(data)
print(hashlib.sha256(data).hexdigest())
