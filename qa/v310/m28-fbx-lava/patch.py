from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='f8440a8c81b4e6e34d129dbf1fdf91f5e88e7a7d07140f8fe26bfd951c22e569'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('function m01BladeAxis(R){','const M28_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e("||K.name==='af37_kristal_golem')K.restArm","||K.name==='af37_kristal_golem'||K.name==='af37_lav_golemi')K.restArm")
e('||P.m27Pose)m09Hands(', '||P.m27Pose||P.m28Pose)m09Hands(')
e('||P.m26Pose||P.m27Pose);','||P.m26Pose||P.m27Pose||P.m28Pose);')
i("  const m10=K.name==='af37_kizil_duellocu'",'''  const m28=K.name==='af37_lav_golemi'&&K.restArm&&!env.dead&&!env.stun&&env.m28&&m01Sample(M28_KEYS,env.m28.q);
  P.m28Pose=m28&&m28[8]>.001?m28:null;
  if(P.m28Pose){
    const w=m28[8];dy=lerp(dy,m28[6]/Hs,w);lean=lerp(lean,m28[7],w);head=lerp(head,-m28[7]*.20,w);thr=0;
  }
''')
i('  if(u.heroType===afM26Kind)env.m26=',"  if(u.heroType===afM28Kind)env.m28=afM28Pose(u,P);\n")
i('let afM01ArcBudget=0;', (H/'lava.js').read_text()+'\n')
e("try{afp295DrawGroundShadows();}catch(_){}drawFallenUnits(dt);",
  "try{afp295DrawGroundShadows();}catch(_){}try{afM28Ground();}catch(_){}drawFallenUnits(dt);")
e("""    AF285_POOLS.push({source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3});""",
  """    const pool={source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3};
    AF285_POOLS.push(pool);afM28PoolByCast.set(c,pool);""")
i('  const L = AFP298_MAP[u && u.heroType]; if (!L) return;',"""  const lava=u?.heroType===afM28Kind&&when==='impact';
  const pool=lava&&c?afM28PoolByCast.get(c):null;
  if(lava&&!pool)return; // the native cast failed or never allocated a real pool
""")
i('    if(f&&u.heroType===afM19Kind&&e.s===22)',"""    if(f&&pool&&e.s===24)afM28SheetPool.set(f,pool);
""")
i('  if(f.card===afM19Kind&&f.a===22&&(f.b|0)===0){',"""  if(f.card===afM28Kind&&f.a===24&&!af285Lite()&&afM28SheetPool.has(f)&&afp298Img(24)?.naturalWidth)return;
""")
e("const labelX=(f.card===afM27Kind||","const labelX=(f.card===afM28Kind||f.card===afM27Kind||")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
