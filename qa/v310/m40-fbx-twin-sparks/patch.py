from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='6b7d6433cbadb643e7fe5060338fad0921a85c0641a6bb244aed104a60df6a87'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M40_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='mage')K.restArm","||K.name==='mage'||K.name==='af37_mavi_buyucu')K.restArm")
e('||P.m39Pose)m09Hands(', '||P.m39Pose||P.m40Pose)m09Hands(')
e('||P.m36Pose||P.m39Pose);','||P.m36Pose||P.m39Pose||P.m40Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m40=K.name==='af37_mavi_buyucu'&&K.restArm&&!env.dead&&!env.stun&&env.m40&&m01Sample(M40_KEYS,env.m40.q);
  P.m40Pose=m40&&m40[8]>.001?m40:null;
''')
i('  if(u.heroType===afM39Kind)env.m39=',"  if(u.heroType===afM40Kind)env.m40=afM40Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'twin.js').read_text()+'\n')
i('  afM39Marks();', "  afM40Impact();\n")
i("      if(f.card===afM39Kind&&f.k==='ability_burst'", "      if(f.card===afM40Kind&&f.k==='ability_bolt'&&afM40Draw(f,p))continue;\n")
e('function af285ResetBattleEffects(){','function af285ResetBattleEffects(){\n  afM40Contacts.length=0;')
e("""    af285Bolt(u,c,this.cast*this.hit,2);
    if(second)af285Bolt(u,{x:second.x},this.cast*this.hit+.12,0,.18);""","""    const a=af285Bolt(u,c,this.cast*this.hit,2);
    if(a)afM40Flights.set(a,{u,i:0});
    if(second){const f=af285Bolt(u,{x:second.x},this.cast*this.hit+.12,0,.18);
      if(f)afM40Flights.set(f,{u,i:1});}""")
e("""    if(valid(c.t))af285Dmg(u,c.t,u.atk*.72,false,'#62b1ff');
    const second=c.data.second;
    af285Later(.12,()=>{if(valid(second))af285Dmg(u,second,u.atk*.57,false,'#9be9ff');});""","""    if(valid(c.t)){
      const shield=c.t.absorb||0,d=af285Dmg(u,c.t,u.atk*.72,false,'#62b1ff');
      if(d>0||(c.t.absorb||0)<shield)afM40Hit(u,c.t,c.lane,0);
    }
    const second=c.data.second;
    af285Later(.12,()=>{if(valid(second)){
      const shield=second.absorb||0,d=af285Dmg(u,second,u.atk*.57,false,'#9be9ff');
      if(d>0||(second.absorb||0)<shield)afM40Hit(u,second,c.lane,1);
    }});""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
