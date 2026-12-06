from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='cdd432f8f82e819c52cf7a22aa84887f5ca5b4f7ce6125257a9b7ea9e85b2f44'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M48_KEYS='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_orman_ruhu')K.restArm","||K.name==='af37_orman_ruhu'||K.name==='af37_golge_avcisi')K.restArm")
e('||P.m47Pose)m09Hands(', '||P.m47Pose||P.m48Pose)m09Hands(')
e('||P.m47Pose);','||P.m47Pose||P.m48Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m48=K.name==='af37_golge_avcisi'&&K.restArm&&!env.dead&&!env.stun&&env.m48&&m01Sample(M48_KEYS,env.m48.q);
  P.m48Pose=m48&&m48[8]>.001?m48:null;
''')
i('  if(u.heroType===afM47Kind)env.m47=',"  if(u.heroType===afM48Kind)env.m48=afM48Pose(u,P);\n")
i('let afM01ArcBudget=0;', (R/'hunt.js').read_text()+'\n')
e('afM47Commit(q,h);','afM47Commit(q,h);afM48Commit(q,h);')
e("""    if(exec&&d>0)af327HealUnit(u,d*.45,u);
    af285Emit('shadow_dash',u,{x0:from,x1:u.x,life:.35,a:exec?1:0});""","""    const m={d,gain:0,exec,uid:t.uid,x:t.x};
    if(exec&&d>0)afM48Heal(m,u,d*.45);
    const f=af285Emit('shadow_dash',u,{x0:from,x1:u.x,life:.35,a:exec?1:0});
    if(f)afM48Slash.set(f,m);""")
i("  if(f.card==='af37_golge_suikastci'&&af310M08DrawVeil(f,p))", "  if(f.card===afM48Kind&&afM48Draw(f,p))return;\n")
z=s
for a,b in reversed(ed):z=z.replace(b,a)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
