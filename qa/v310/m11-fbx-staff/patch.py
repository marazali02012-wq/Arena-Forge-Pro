from pathlib import Path
import hashlib,json,sys
a,b=map(Path,sys.argv[1:]); raw=a.read_bytes(); s=raw.decode(); edits=[]
assert hashlib.sha256(raw).hexdigest()=="9e7c3259eba0610aba1a92408bee261d36c7fabb344627c33d53c2d7e02c7387"
d=json.loads(Path(__file__).with_name("keys.json").read_text())
assert [d[k]["contact"] for k in ("normal","special")]==[16,8]
def edit(x,y):
 global s
 assert s.count(x)==1,(x,s.count(x))
 s=s.replace(x,y,1);edits.append((x,y))
edit("function m01BladeAxis(R){","const M11_KEYS="+json.dumps({k:v['keys'] for k,v in d.items()},separators=(',',':'))+";\nfunction m01BladeAxis(R){")
edit('||K.name==="af37_kizil_duellocu")K.restArm','||K.name==="af37_kizil_duellocu"||K.name==="af37_dovus_ustasi")K.restArm')
edit("    if(P.m09Pose||P.m10Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose);","    if(P.m09Pose||P.m10Pose||P.m11Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose);")
edit("    const ax=i===1&&P.m10Pose","    const ax=i===1&&P.m11Pose&&R.w?.[0]?.c?[R.w[0].c[0]-R.hR[0],R.w[0].c[1]-R.hR[1]]:i===1&&P.m10Pose")
edit("  const m10=K.name==='af37_kizil_duellocu'",'''  const m11=K.name==='af37_dovus_ustasi'&&K.restArm&&!env.dead&&!env.stun&&env.m11&&
    m01Sample(M11_KEYS[env.m11.kind],env.m11.t,3);
  P.m11Pose=m11&&m11[8]>.001?m11:null;
  if(P.m11Pose){
    const w=m11[8],a=R.w[0].c;
    const ph=Math.atan2(a[1]-R.hR[1],(a[0]-R.hR[0])*R.f)/D2R+lean-arm[W_]-elb[W_];
    dy=lerp(dy,m11[6]/Hs,w);lean=lerp(lean,m11[7],w);
    phiW=ph+wrap((m11[3]-ph)*D2R)/D2R*w;thr=0;
  }
  const m10=K.name==='af37_kizil_duellocu' ''')
edit('const afM10ContactTime=new WeakMap();','const afM10ContactTime=new WeakMap();\nconst afM11ContactTime=new WeakMap();')
edit("""  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.heroType==='af37_kizil_duellocu'""","""  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.heroType==='af37_dovus_ustasi'&&u.hp>0&&!env.stun&&!u._afBattleGhost){
    if(P?.s===AF285_WIND)env.m11={kind:'special',t:-1+P.p*.77};
    else if(P?.s===AF285_CAST)env.m11={kind:'special',t:-.23+P.p*.23};
    else if(P?.s===AF285_REC&&Math.abs((afM11ContactTime.get(u)??-9)-u._af285A)<.08)
      env.m11={kind:'special',t:P.p};
    else if(!P){
      const age=elapsed-(u._afHitAt??-9);
      if(age>=0&&age<.34)env.m11={kind:'normal',t:age/.34};
      else if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
        env.m11={kind:'normal',t:Math.min(-.003,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
    }
  }
  if(u.heroType==='af37_kizil_duellocu'""")
edit("""    af285Dmg(u,t,u.atk*.9,true,'#ffe0b0');af285Knock(u,t,.022);af285Delay(u,t,.3);
    af285Emit('counter_strike',u,{x0:t.x,life:.4});""","""    af285Dmg(u,t,u.atk*.9,true,'#ffe0b0');af285Knock(u,t,.022);af285Delay(u,t,.3);
    afM11ContactTime.set(u,elapsed);
    const f=af285Emit('counter_strike',u,{x0:t.x,life:.4});
    afM11Ripostes.set(f,{u,t,origin:null});""")
edit("let afM01ArcBudget=0;",Path(__file__).with_name("staff.js").read_text()+"\nlet afM01ArcBudget=0;")
edit("  afM10ActiveSeals();afM10NormalCuts();","  afM10ActiveSeals();afM10NormalCuts();afM11DrawContacts();")
edit("      if(!afM03FrostDraw(f,p)&&","      if(!afM11RiposteDraw(f,p)&&!afM03FrostDraw(f,p)&&")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light'","   if(u.heroType==='af37_dovus_ustasi'&&!ranged&&style==='slash'&&afM11Contact(u,target))return;\n   let key=['bow','bullet'].includes(style)?'sparks_light'")
edit("const swordTitle=f.card==='af37_kilicli_asker'||f.card==='af37_agir_zirhli'||f.card==='af37_kizil_duellocu';",
     "const swordTitle=f.card==='af37_kilicli_asker'||f.card==='af37_agir_zirhli'||f.card==='af37_kizil_duellocu'||f.card==='af37_dovus_ustasi';")
rev=s
for x,y in reversed(edits):rev=rev.replace(y,x,1)
assert rev.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
