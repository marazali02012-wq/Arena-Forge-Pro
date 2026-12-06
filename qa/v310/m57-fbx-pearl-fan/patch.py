from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='9fa89f4f7cca67cc80404b699e8c2767b11b40b41fe5cb9cd83f049b817820d5'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M57_RELOAD='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'fan.js').read_text()+'\n')
i('  afM56Draw();','  afM57Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM57Openings=new WeakMap();afM57Shards=[];\n")
e("else if(af285Deflect(s.u,s.target))s.fizzled=true;", "else if(af285Deflect(s.u,s.target,s))s.fizzled=true;")
e("function af285Deflect(att,t){","function af285Deflect(att,t,shot){")
e("  af285Stat(t.heroType,'deflected');\n  af291Effect(t,t,2);","  af285Stat(t.heroType,'deflected');\n  af291Effect(t,t,2);\n  afM57Record(t,shot);")
e("  plan(u){const t=af285Front(u,.32).find(v=>af323IsShooter(v));return t?{t:u}:null;},","  plan(u){const t=af285Front(u,.32).find(v=>af323IsShooter(v));return t?{t:u}:null;},\n  onWind(u){afM57Open(u);},")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
