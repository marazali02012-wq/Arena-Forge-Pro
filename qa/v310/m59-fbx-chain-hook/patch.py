from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='841725791059386cd5c73dd4fc14ce3f52f70d7b353538e5a1bea09739d6d824'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M59_THRUST='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'chain.js').read_text()+'\n')
i('  afM58Draw();','  afM59Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM59Chips=[];\n")
e("  af285Dmg(u,t,u.atk*1.14,true,'#ffe2a4');","  const old=t.absorb||0,dealt=af285Dmg(u,t,u.atk*1.14,true,'#ffe2a4');\n  afM59Strike(u,t,dealt>0,(t.absorb||0)<old);")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
