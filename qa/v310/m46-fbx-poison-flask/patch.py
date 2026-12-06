from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='082f977e138c57754ec729b6a10dc98f55cb87c7935a47e0dc427427bba798c2'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M46_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_ruh_cagirici')K.restArm","||K.name==='af37_ruh_cagirici'||K.name==='af37_zehirci')K.restArm")
e('||P.m45Pose)m09Hands(', '||P.m45Pose||P.m46Pose)m09Hands(')
e('||P.m45Pose);','||P.m45Pose||P.m46Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m46=K.name==='af37_zehirci'&&K.restArm&&!env.dead&&!env.stun&&env.m46&&m01Sample(M46_KEYS,env.m46.q);
  P.m46Pose=m46&&m46[8]>.001?m46:null;
''')
i('  if(u.heroType===afM45Kind)env.m45=',"  if(u.heroType===afM46Kind)env.m46=afM46Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'flask.js').read_text()+'\n')
i("  afM45Draw();","  afM46Draw();\n")
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM46Poison=new WeakMap();\n")
i("      if(f.card===afM44Kind&&f.k==='ability_bolt'", "      if(f.card===afM46Kind&&f.k==='ability_bolt'&&afM46Vial(f,p))continue;\n")
e("  onCast(u,c){c.data.launchX=u.x;af285Bolt(u,c,this.cast,4,.75);},",
  "  onCast(u,c){c.data.launchX=u.x;const f=af285Bolt(u,c,this.cast,4,.75);if(f)afM46Throws.set(f,{u,o:null});},")
e("""    af327AddDot(t,Math.min(u.atk*.34,Math.max(2,t.maxHp*.027)),t.isBoss?1.8:3,'poison',u.team,u.heroType,u);
    af285LibEmit(u,'fx_poison_flask'""","""    const before=t.dots?.poison,oldUntil=before?.until;
    af327AddDot(t,Math.min(u.atk*.34,Math.max(2,t.maxHp*.027)),t.isBoss?1.8:3,'poison',u.team,u.heroType,u);
    const dot=t.dots?.poison;
    if(dot?.source===u&&dot.until>elapsed&&(dot!==before||dot.until>oldUntil))afM46Poison.set(t,{u,dot});
    af285LibEmit(u,'fx_poison_flask'""")
e("||f.card===afM44Kind||f.card===afM45Kind;","||f.card===afM44Kind||f.card===afM45Kind||f.card===afM46Kind;")
e("const labelX=(f.card===afM45Kind","const labelX=(f.card===afM46Kind||f.card===afM45Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
