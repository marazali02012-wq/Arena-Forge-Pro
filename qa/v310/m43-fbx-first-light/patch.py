from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='a69010c7852abf10f8578bffccd39f9bbc12f34d97d57307ae3661217820578e'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M43_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_golge_buyucusu')K.restArm","||K.name==='af37_golge_buyucusu'||K.name==='af37_isik_sifacisi')K.restArm")
e('||P.m42Pose)m09Hands(', '||P.m42Pose||P.m43Pose)m09Hands(')
e('||P.m42Pose);','||P.m42Pose||P.m43Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m43=K.name==='af37_isik_sifacisi'&&K.restArm&&!env.dead&&!env.stun&&env.m43&&m01Sample(M43_KEYS,env.m43.q);
  P.m43Pose=m43&&m43[8]>.001?m43:null;
''')
i('  if(u.heroType===afM42Kind)env.m42=',"  if(u.heroType===afM43Kind)env.m43=afM43Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'light.js').read_text()+'\n')
i("  afM42Draw();","  afM43Draw();\n")
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM43Queue=new WeakMap();afM43Lights=new WeakMap();\n")
e("    const v=u._vis,col=h.shaman?", "    if(afM43ReplaceCommon(h,u))continue;\n    const v=u._vis,col=h.shaman?")
e("  if(af378Heals.length){for(const q of af378Heals.splice(0))af327HealUnit(q[0],q[1],q[2],q[3]);}","  if(af378Heals.length){for(const q of af378Heals.splice(0)){const h=af327HealUnit(q[0],q[1],q[2],q[3]);afM43Commit(q,h);}}")
e("""    if(dot)delete t.dots[dot];
    af327HealUnit(t,t.maxHp*.18,u);
    for(const a of af285Allies(t,.06))if(a!==t)af327HealUnit(a,a.maxHp*.06,u);
    af285LibEmit(u,'fx_holy_light'""","""    if(dot&&delete t.dots[dot])afM43Clean(u,t,dot);
    afM43Apply(t,t.maxHp*.18,u,true);
    for(const a of af285Allies(t,.06))if(a!==t)afM43Apply(a,a.maxHp*.06,u,false);
    af285LibEmit(u,'fx_holy_light'""")
e("||f.card===afM17Kind||f.card===afM41Kind;","||f.card===afM17Kind||f.card===afM41Kind||f.card===afM43Kind;")
e("const labelX=(f.card===afM41Kind","const labelX=(f.card===afM43Kind||f.card===afM41Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
