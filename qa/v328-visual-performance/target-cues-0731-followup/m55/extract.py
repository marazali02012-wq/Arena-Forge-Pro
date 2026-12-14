from pathlib import Path
import re,sys,hashlib
s=Path(sys.argv[1]).read_bytes();sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(s)==(sys.argv[2] if len(sys.argv)==3 else 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743')
names='af285Foes af285Front af285Phase af285Begin af285Retarget af285BeginCast af285Impact af285Bolt af285ClockStep af285Stun af285Hittable af285ValidTarget af285Dir af285Pushable af285Bite afp177Release af327Timed afM55Begin afM55Mark afM55Poly afM55Solid afM55Dial afM55Read afM55Draw af285Pos'.split()
for name in names:
 i=s.index(b'\nfunction '+name.encode()+b'(')+1;k=s.index(b'\n',i);l=s[i:k]
 print((l if l.count(b'{')==l.count(b'}') else s[i:s.index(b'\n}',i)+2]).decode())
for a in [b'AF285_DEFS.afn_kirik_saat_efendisi=',b'AF285_VFX.clock_field=function',b'const afA10ClockFieldReceipt=',b'const M55_INTERACT=',b'const afM55Clamp=',b'let afM55Winds=',b'const afM55Tooth=',b'const afM55Needle=',b'const afM55Gem=',b'const afM55Brass=',b'const afM55Blue=']:
 i=s.index(a);sep=b'\n};' if a.startswith(b'AF285_') else b';';print(s[i:s.index(sep,i)+len(sep)].decode())
