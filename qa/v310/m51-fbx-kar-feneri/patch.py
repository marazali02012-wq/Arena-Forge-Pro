from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='8466935a2d45f20fdcec560928d5131e233fad49c0e4009a1017193d55ac8ce2'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M51_LIFT='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'lantern.js').read_text()+'\n')
i('  afM50Draw();','  afM51Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM51Glow=new WeakMap();\n")
e('afM48Commit(q,h);','afM48Commit(q,h);afM51Commit(q,h);')
e("      if(af327HealUnit(v,v.maxHp*(v===t?.14:.07),u)>0)","      if(afM51Heal(v,v.maxHp*(v===t?.14:.07),u,v===t)>0)")
e("const labelX=(f.card===afM50Kind","const labelX=(f.card===afM51Kind||f.card===afM50Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
