from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='2a0f4365628607000e71b98528f78ccb4ffc7947dcef15746ab321cdd0f94a00'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M36_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_savas_muhendisi')K.restArm","||K.name==='af37_savas_muhendisi'||K.name==='af37_alev_silahcisi')K.restArm")
e('||P.m35Pose)m09Hands(', '||P.m35Pose||P.m36Pose)m09Hands(')
e('||P.m34Pose||P.m35Pose);','||P.m34Pose||P.m35Pose||P.m36Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m36=K.name==='af37_alev_silahcisi'&&K.restArm&&!env.dead&&!env.stun&&env.m36&&m01Sample(M36_KEYS,env.m36.q);
  P.m36Pose=m36&&env.m36.m>.001?m36.slice():null;
  if(P.m36Pose){P.m36Pose[8]*=env.m36.m;phiW=NaN;}
''')
i('  if(u.heroType===afM35Kind)env.m35=',"  if(u.heroType===afM36Kind)env.m36=afM36Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'ember.js').read_text()+'\n')
i('  afM01ArcBudget=4;', "  afM36Burns();\n")
e("""    for(const v of [t,...behind]){af285Dmg(u,v,u.atk*.45,false,'#ffb36b');af285Burn(u,v,u.atk*.10,2.5);af285Emit('scorch',u,{x0:v.x,life:1.3});}""","""    for(const v of [t,...behind]){
      af285Dmg(u,v,u.atk*.45,false,'#ffb36b');
      const prior=v.dots?.burn,until=prior?.until||0;
      af285Burn(u,v,u.atk*.10,2.5);
      const live=v.dots?.burn;
      if(v.hp>0&&live?.until>elapsed&&(live!==prior||live.until>until)&&!v.isBarrier&&!(v.immuneUntil>elapsed))
       afM36Embers.set(v,{b:live,t:elapsed});
      af285Emit('scorch',u,{x0:v.x,life:1.3});
    }""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
