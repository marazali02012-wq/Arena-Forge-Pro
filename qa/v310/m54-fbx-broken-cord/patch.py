from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='c0bed7c9c65e0bf38c135cc3ebf4b70b0dd486e9e14a735ee43e4d17c20f464a'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M54_TUG='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'cord.js').read_text()+'\n')
i('  afM53Draw();','  afM54Fly();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM54Shots=new WeakMap();\n")
e("  onCast(u,c){af285Bolt(u,c,this.cast,5,.35);},","  onCast(u,c){af285Bolt(u,c,this.cast,5,.35);afM54Begin(u,c,this.cast);},")
e("const labelX=(f.card===afM53Kind","const labelX=(f.card===afM54Kind||f.card===afM53Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
