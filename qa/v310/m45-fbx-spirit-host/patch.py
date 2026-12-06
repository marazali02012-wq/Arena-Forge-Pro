from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='e9237689ca3b959a7597a744342542a70822d28016403d1a297cad3648b34a65'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M45_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_nekromanci')K.restArm","||K.name==='af37_nekromanci'||K.name==='af37_ruh_cagirici')K.restArm")
e('||P.m44Pose)m09Hands(', '||P.m44Pose||P.m45Pose)m09Hands(')
e('||P.m44Pose);','||P.m44Pose||P.m45Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m45=K.name==='af37_ruh_cagirici'&&K.restArm&&!env.dead&&!env.stun&&env.m45&&m01Sample(M45_KEYS,env.m45.q);
  P.m45Pose=m45&&m45[8]>.001?m45:null;
''')
i('  if(u.heroType===afM44Kind)env.m44=',"  if(u.heroType===afM45Kind)env.m45=afM45Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'host.js').read_text()+'\n')
i("  afM44Draw();","  afM45Draw();\n")
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM45Birth=new WeakMap();\n")
e("  impact(u,c){if(u.lane!==c.lane)return;for(let i=0;i<2;i++)af285Spirit(u,8,.49,.49);}",
  "  impact(u,c){if(u.lane!==c.lane)return;for(let i=0;i<2;i++){const t=af285Spirit(u,8,.49,.49);if(t)afM45Born(u,t,i);}}")
e("||f.card===afM43Kind||f.card===afM44Kind;","||f.card===afM43Kind||f.card===afM44Kind||f.card===afM45Kind;")
e("const labelX=(f.card===afM44Kind","const labelX=(f.card===afM45Kind||f.card===afM44Kind")
e("function af332Summon(side,type,lane,life,hpMul,atkMul,i,requestedX=null){","function af332Summon(side,type,lane,life,hpMul,atkMul,i,requestedX=null,markBirth=false){")
e(" af327Fx({kind:'blink',lane,x0:x,life:.6,color:'#a6ff9c'});"," const flash={kind:'blink',lane,x0:x,life:.6,color:'#a6ff9c'};if(markBirth)afM45FlatRing.add(flash);af327Fx(flash);")
e("const spirit=af332Summon(side,'af37_iskelet_savasci',u.lane,life,hpMul,atkMul,0,at);",
  "const spirit=af332Summon(side,'af37_iskelet_savasci',u.lane,life,hpMul,atkMul,0,at,u.heroType===afM45Kind);")
e("ctx.restore();af327Ring(x,y,px*.4,px*.13,col,a,2);continue;}","ctx.restore();if(!afM45FlatRing.has(f))af327Ring(x,y,px*.4,px*.13,col,a,2);continue;}")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
