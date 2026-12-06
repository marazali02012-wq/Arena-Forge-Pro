from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='3fa89d331fed83d00866bdca7dd4c9bfdb6579be89e2359f45ffe124c8dd3cc2'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M52_LOCK='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'repair.js').read_text()+'\n')
i('  afM51Draw();','  afM52Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM52Reset();\n")
e("if(c.data.portal&&af285PortalRepair(u,12)){","if(c.data.portal&&afM52PortalRepair(u,c)){")
e("    af285BoneWall(t,Math.ceil(t.maxHp*.17),3);","    afM52Wall(t,Math.ceil(t.maxHp*.17),3);")
e("const labelX=(f.card===afM51Kind","const labelX=(f.card===afM52Kind||f.card===afM51Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
