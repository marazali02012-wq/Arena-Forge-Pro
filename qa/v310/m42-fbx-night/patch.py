from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='61772e5cc5a2aac44a5a2e048c5fc2ed064b8ba0b1d7ef19a67bd1aabdbba246'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M42_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_ates_buyucusu')K.restArm","||K.name==='af37_ates_buyucusu'||K.name==='af37_golge_buyucusu')K.restArm")
e('||P.m41Pose)m09Hands(', '||P.m41Pose||P.m42Pose)m09Hands(')
e('||P.m41Pose);','||P.m41Pose||P.m42Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m42=K.name==='af37_golge_buyucusu'&&K.restArm&&!env.dead&&!env.stun&&env.m42&&m01Sample(M42_KEYS,env.m42.q);
  P.m42Pose=m42&&m42[8]>.001?m42:null;
''')
i('  if(u.heroType===afM41Kind)env.m41=',"  if(u.heroType===afM42Kind)env.m42=afM42Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'night.js').read_text()+'\n')
i("  afM40Impact();","  afM42Draw();\n")
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM42Marks=new WeakMap();\n")
e("""    if(!t.isBarrier){af327Timed(t,'tslow','tslowUntil',t.isBoss?1.12:1.3,3);af327Timed(t,'vuln','vulnUntil',.12,3);}
    af285LibEmit(u,'fx_shadow_strike'""","""    if(!t.isBarrier){
      const mul=t.isBoss?1.12:1.3;
      const slow=af327Timed(t,'tslow','tslowUntil',mul,3),vuln=af327Timed(t,'vuln','vulnUntil',.12,3);
      if(slow||vuln)afM42Note(t,slow,vuln,mul);
    }
    af285LibEmit(u,'fx_shadow_strike'""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
