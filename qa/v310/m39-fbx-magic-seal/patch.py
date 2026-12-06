from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='4a0bea9bc629b41015d2479c98770365f33c04fcd12c1bcda14eec4b4eec289a'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M39_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_alev_silahcisi')K.restArm","||K.name==='af37_alev_silahcisi'||K.name==='mage')K.restArm")
e('||P.m36Pose)m09Hands(', '||P.m36Pose||P.m39Pose)m09Hands(')
e('||P.m35Pose||P.m36Pose);','||P.m35Pose||P.m36Pose||P.m39Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m39=K.name==='mage'&&K.restArm&&!env.dead&&!env.stun&&env.m39&&m01Sample(M39_KEYS,env.m39.q);
  P.m39Pose=m39&&m39[8]>.001?m39:null;
''')
i('  if(u.heroType===afM36Kind)env.m36=',"  if(u.heroType===afM39Kind)env.m39=afM39Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'seal.js').read_text()+'\n')
i('  afM38Draw();', "  afM39Marks();\n")
i("      if(f.card===afM37Kind&&f.k==='ability_burst'", "      if(f.card===afM39Kind&&f.k==='ability_burst'&&afM39Draw(f,p))continue;\n")
e("""    af327Timed(t,'vuln','vulnUntil',t.isBoss?.065:.18,2.25);
    af285Emit('arcane_seal',u,{x0:t.x,life:.68});""","""    const v=t.isBoss?.065:.18;
    if(af327Timed(t,'vuln','vulnUntil',v,2.25))afM39Seals.set(t,{n:v,at:elapsed,until:t.vulnUntil});
    af285Emit('arcane_seal',u,{x0:t.x,life:.68});""")
e("""      af285Dmg(u,t,u.atk*.87,false,'#d2b1ff');
      af285Effect(u,'ability_burst',t.x,.36,5,.77);""","""      const pre=t.absorb||0,dealt=af285Dmg(u,t,u.atk*.87,false,'#d2b1ff');
      const f=af285Effect(u,'ability_burst',t.x,.36,5,.77);
      if(f&&(dealt>0||(t.absorb||0)<pre))afM39Hit.add(f);""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
