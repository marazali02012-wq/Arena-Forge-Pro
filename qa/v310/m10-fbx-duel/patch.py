from pathlib import Path
import hashlib,json,sys
a,b=map(Path,sys.argv[1:]); raw=a.read_bytes(); s=raw.decode(); edits=[]
assert hashlib.sha256(raw).hexdigest()=="25c20529683f61bee3d4c79eac0ddeae720eacd333dc9d73502aa90204cda0f8"
d=json.loads(Path(__file__).with_name("keys.json").read_text())
assert [d[k]["contact"] for k in ("normal","special")]==[11,19]
def edit(x,y):
 global s
 assert s.count(x)==1,(x,s.count(x))
 s=s.replace(x,y,1);edits.append((x,y))
edit("function m01BladeAxis(R){","const M10_KEYS="+json.dumps({k:v['keys'] for k,v in d.items()},separators=(',',':'))+";\nfunction m01BladeAxis(R){")
edit('||K.name==="af37_cuce_savasci")K.restArm','||K.name==="af37_cuce_savasci"||K.name==="af37_kizil_duellocu")K.restArm')
edit("    if(P.m09Pose)m09Hands(K,out,i,P.m09Pose);","    if(P.m09Pose||P.m10Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose);")
edit("    const ax=i===0&&P.m09Pose","    const ax=i===1&&P.m10Pose&&R.w?.[0]?.p?[R.w[0].p.at(-1)[0]-R.hR[0],R.w[0].p.at(-1)[1]-R.hR[1]]:i===0&&P.m09Pose")
edit("  const m01=K.name==='af37_kilicli_asker'",'''  const m10=K.name==='af37_kizil_duellocu'&&K.restArm&&!env.dead&&!env.stun&&env.m10&&
    m01Sample(M10_KEYS[env.m10.kind],env.m10.t,3);
  P.m10Pose=m10&&m10[8]>.001?m10:null;
  if(P.m10Pose){
    const w=m10[8],a=R.w[0].p.at(-1);
    const ph=Math.atan2(a[1]-R.hR[1],(a[0]-R.hR[0])*R.f)/D2R+lean-arm[W_]-elb[W_];
    dy=lerp(dy,m10[6]/Hs,w);lean=lerp(lean,m10[7],w);
    phiW=ph+wrap((m10[3]-ph)*D2R)/D2R*w;thr=0;
  }
  const m01=K.name==='af37_kilicli_asker' ''')
edit('const afM09ContactTime=new WeakMap();','const afM09ContactTime=new WeakMap();\nconst afM10ContactTime=new WeakMap();')
edit("""  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.heroType==='af37_cuce_savasci'""","""  const P=af285PoseOf(u),r=afM01HitVisual.get(u);
  if(u.heroType==='af37_kizil_duellocu'&&u.hp>0&&!env.stun&&!u._afBattleGhost){
    if(P?.s===AF285_WIND)env.m10={kind:'special',t:-1+P.p*.79};
    else if(P?.s===AF285_CAST)env.m10={kind:'special',t:-.21+P.p*.21};
    else if(P?.s===AF285_REC&&Math.abs((afM10ContactTime.get(u)??-9)-u._af285A)<.08)
      env.m10={kind:'special',t:P.p};
    else if(!P){
      const age=elapsed-(u._afHitAt??-9);
      if(age>=0&&age<.34)env.m10={kind:'normal',t:age/.34};
      else if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt)
        env.m10={kind:'normal',t:Math.min(-.003,-1+(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt))};
    }
  }
  if(u.heroType==='af37_cuce_savasci'""")
edit("    af285Dmg(u,t,u.atk*.58,true,'#ffc0a0');","    af285Dmg(u,t,u.atk*.58,true,'#ffc0a0');\n    afM10ContactTime.set(u,elapsed);")
edit('function af310M09ForgeImage(){',Path(__file__).with_name('seal.js').read_text()+'\nfunction af310M09ForgeImage(){')
edit("    if(e.at==='body')AFP298_BODYFX.set(u,f);","""    if(e.at==='body')AFP298_BODYFX.set(u,f);
    if(f.card===afM10SealKey&&e.s===7)
      afM10SheetSource.set(f,{target:afM10ContactTime.get(u)===elapsed?u._af285DuelTarget:null});""")
edit('AF285_VFX.sheetfx = function (f, p) {','AF285_VFX.sheetfx = function (f, p) {\n  if(afM10HitSeal(f,p))return;')
edit("  const activeCaptions=af285Fx.filter(f=>f.k==='label'","  afM10ActiveSeals();afM10NormalCuts();\n  const activeCaptions=af285Fx.filter(f=>f.k==='label'")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light'","   if(u.heroType==='af37_kizil_duellocu'&&!ranged&&style==='slash'&&afM10NormalAdmit(u,target))return;\n   let key=['bow','bullet'].includes(style)?'sparks_light'")
rev=s
for x,y in reversed(edits):rev=rev.replace(y,x,1)
assert rev.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
