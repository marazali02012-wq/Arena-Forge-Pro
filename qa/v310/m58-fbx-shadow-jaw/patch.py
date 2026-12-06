from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='b0930fd565c5a72bc03fedba57503a16633ca1695dd52205b115094b3879ae48'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M58_HOOK='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'jaw.js').read_text()+'\n')
i('  afM57Draw();','  afM58Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM58Bites=[];afM58Captive=new WeakMap();\n")
e("  af285Dmg(u,t,u.atk*.62,true,'#dc9fff');","  const prior=t.absorb||0,deal=af285Dmg(u,t,u.atk*.62,true,'#dc9fff');\n  afM58Hit(u,t,deal>0,(t.absorb||0)<prior);")
e("  af285Emit('jaw_hold',u,{x0:u.x,life:1.58,a:af330Uid(u),b:af330Uid(t)});","  af285Emit('jaw_hold',u,{x0:u.x,life:1.58,a:af330Uid(u),b:af330Uid(t)});\n  if(u.heroType===afM58Kind)afM58Hold(u,t);")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
