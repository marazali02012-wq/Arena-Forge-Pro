from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='a1436ae132f6c6d2e48e3571fd48e9bbd077cea57e21881d41c6ef7e7142c28e'
def e(a,b,n=1):
 global s
 assert s.count(a)==n,(s.count(a),n,a[:170]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M47_KEYS='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_zehirci')K.restArm","||K.name==='af37_zehirci'||K.name==='af37_orman_ruhu')K.restArm")
e('||P.m46Pose)m09Hands(', '||P.m46Pose||P.m47Pose)m09Hands(')
e('||P.m46Pose);','||P.m46Pose||P.m47Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m47=K.name==='af37_orman_ruhu'&&K.restArm&&!env.dead&&!env.stun&&env.m47&&m01Sample(M47_KEYS,env.m47.q);
  P.m47Pose=m47&&m47[8]>.001?m47:null;
''')
i('  if(u.heroType===afM46Kind)env.m46=',"  if(u.heroType===afM47Kind)env.m47=afM47Pose(u,P);\n")
i('let afM01ArcBudget=0;', (R/'sprout.js').read_text()+'\n')
i('  afM46Draw();','  afM47Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM47Hot=new WeakMap();afM47Green=new WeakMap();afM47Slow=new WeakMap();\n")
e('afM43Commit(q,h);','afM43Commit(q,h);afM47Commit(q,h);')
e('if(stronger){u[vk]=val;','if(stronger){if(vk===\'hot\'&&uk===\'hotUntil\')afM47Hot.delete(u);u[vk]=val;')
e('if(equal){u[uk]=Math.max','if(equal){if(vk===\'hot\'&&uk===\'hotUntil\')afM47Hot.delete(u);u[uk]=Math.max')
e('u._hotAcc-=h;af327HealUnit(u,h,null);','u._hotAcc-=h;const m47=afM47Hot.get(u);if(m47&&u.hot===m47.v&&u.hotUntil===m47.end)afM47Heal(u,h,null,false);else af327HealUnit(u,h,null);',2)
e("""    af327HealUnit(t,t.maxHp*.04,u);
    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3);
    t._af285Vine=elapsed;t._af285VineEnd=elapsed+3;
    for(const v of af285Foes(u,t.lane,t.x,.05))af264Slow(v,1,2.5);""","""    afM47Heal(t,t.maxHp*.04,u,true);
    const h=t.maxHp*.16/3,old=t.hotUntil||0,oldV=t.hot;
    if(af327Timed(t,'hot','hotUntil',h,3)&&(t.hot!==oldV||t.hotUntil>old))afM47Hot.set(t,{v:t.hot,end:t.hotUntil});
    t._af285Vine=elapsed;t._af285VineEnd=elapsed+3;
    for(const v of af285Foes(u,t.lane,t.x,.05)){
      const prev=v.slowUntil||0;
      if(af264Slow(v,1,2.5)&&v.slowUntil>prev)afM47Slow.set(v,{until:v.slowUntil,dur:v.isBoss?.5:1});
    }""")
e("const healed=Number.isFinite(u._af285LastHp)&&u.hp>u._af285LastHp+.4;","const healed=afM47Green.get(u)?.t===elapsed;")
e("||f.card===afM45Kind||f.card===afM46Kind;","||f.card===afM45Kind||f.card===afM46Kind||f.card===afM47Kind;")
e("const labelX=(f.card===afM46Kind","const labelX=(f.card===afM47Kind||f.card===afM46Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
