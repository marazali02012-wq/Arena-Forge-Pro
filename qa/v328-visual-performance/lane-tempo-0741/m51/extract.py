from pathlib import Path
import re,sys,hashlib
s=sys.stdin.buffer.read() if sys.argv[1]=='-' else Path(sys.argv[1]).read_bytes();sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(s)==(sys.argv[2] if len(sys.argv)==3 else 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743')
names='af285Allies af285Foes af285Front af285Wounded af285Phase af285Begin af285Retarget af285BeginCast af285Impact af285Hittable af285Dir af285Busy af285PoseOf af285Pos af285LibEmit af285NetFx af285ApplyNetFx af264HealAmount af327HealUnit af327Text afM51Commit afM51Heal afM51Facet afM51Star afM51Recall afM51Draw'.split()
for name in names:
 i=s.index(b'\nfunction '+name.encode()+b'(')+1;k=s.index(b'\n',i);l=s[i:k]
 print((l if l.count(b'{')==l.count(b'}') else s[i:s.index(b'\n}',i)+2]).decode())
for a in [b'AF285_DEFS.afn_kar_fenercisi=',b'AF285_VFX.lib=function',b'const M51_LIFT=',b'const afM51Kind=',b'let afM51Glow=',b'const afM51Queue=']:
 i=s.index(a);sep=b'\n};' if a.startswith(b'AF285_') else b';';print(s[i:s.index(sep,i)+len(sep)].decode())
order=[b'drawHero(u);}});afBattleDrawGhost();',b'try{af285Draw();}catch(_){}',b'af320Order.forEach(af320DrawHud)',b'drawShots(dt);drawCombatTexts(dt);']
ind=[s.index(x) for x in order];assert ind==sorted(ind)
