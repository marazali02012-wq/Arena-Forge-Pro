from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='b722a3c69598c946ff968b7395be6ff702ca33a77caa5aff58ee8f0ce947f679'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M53_PULL='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'thread.js').read_text()+'\n')
i('  afM52Draw();','  afM53Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM53Lines=new WeakMap();afM53Knots=new WeakMap();\n")
e("  onCast(u,c){c.data.launchX=u.x;af285Bolt(u,c,this.cast,0,.16);},",
  "  onCast(u,c){c.data.launchX=u.x;af285Bolt(u,c,this.cast,0,.16);afM53Begin(u,c,this.cast);},")
e("    if(af264Root(t,1.05))af285LibEmit(u,'fx_storm_bind',t.x,t.lane,.55,3,11,1.35);",
  "    if(af264Root(t,1.05)){afM53Knot(t);af285LibEmit(u,'fx_storm_bind',t.x,t.lane,.55,3,11,1.35);}")
e("const labelX=(f.card===afM52Kind","const labelX=(f.card===afM53Kind||f.card===afM52Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
