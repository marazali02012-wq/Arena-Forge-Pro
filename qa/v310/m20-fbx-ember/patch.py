from pathlib import Path
import hashlib,sys,json
a,b=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=a.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='52c6a9af54fe575878a0781c71f0b09989e7ed936a87a8c156fb53bc169ff2f5'
ed=[]
def rep(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:120])
 s=s.replace(x,y,1);ed.append((x,y))
def add(x,pre):rep(x,pre+x)
add('function m01BladeAxis(R){','const M20_KEYS='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
rep('||K.m19Rigid)K.restArm','||K.m19Rigid||K.name==="af37_alev_muhafizi")K.restArm')
before='||P.m19Pose)m09Hands(K,out,i,P.m09Pose||P.m10Pose||P.m11Pose||P.m12Pose||P.m13Pose||P.m14Pose||P.m15Pose||P.m16Pose||P.m17Pose||P.m18Pose||P.m19Pose);'
rep(before,before.replace('||P.m19Pose)','||P.m19Pose||P.m20Pose)'))
add("  const m10=K.name==='af37_kizil_duellocu'",'''  const m20=K.restArm&&!env.dead&&!env.stun&&env.m20&&m01Sample(M20_KEYS[env.m20.k],env.m20.q,3);
  P.m20Pose=m20&&m20[8]>.001?m20:null;
  if(P.m20Pose){
    const w=m20[8],a=R.w[0].p.at(-1),ph=Math.atan2(a[1]-R.hR[1],(a[0]-R.hR[0])*R.f)/D2R+m20[7]-arm[W_]-elb[W_];
    dy=lerp(dy,m20[6]/Hs,w);lean=lerp(lean,m20[7],w);
    phiW=ph+wrap((m20[3]-ph)*D2R)/D2R*w;head=lerp(head,-m20[7]*.23,w);thr=0;
  }
''')
rep('  if(u.heroType===afM19Kind)env.m19=afM19Phase(u,env,P);','  if(u.heroType===afM19Kind)env.m19=afM19Phase(u,env,P);\n  if(u.heroType===afM20Kind)env.m20=afM20Phase(u,env,P);')
add('let afM01ArcBudget=0;', (H/'ember.js').read_text()+'\n')
add("      if(f.k==='ice_spikes'&&f.card===afM19Kind&&afM19Lock(f,p))continue;",
 "      if(f.card===afM20Kind&&f.k==='ember_nova'&&afM20Burst(f,p))continue;\n")
rep('AF285_CUE.ember_gather=function(u,p){','AF285_CUE.ember_gather=function(u,p){\n  if(u.heroType===afM20Kind){afM20Gather(u,p);return;}')
needle="  if(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'&&afM04Land(f,p,c))return;"
add(needle,"""  if(f.card===afM20Kind&&name==='fx_fire_shield'){
    // Preserve atlas fire at the real impact, seen as floor flare instead of a false defense.
    af285FxFrame(name,frame,c.x,c.y+2,c.px*.64,.68*(1-.45*p),f.team==='enemy',1.60);
    return;
  }
""")
rep("const labelX=f.card===afM19Kind?","const labelX=f.card===afM20Kind?afM17CaptionX(pos,half,f.team):f.card===afM19Kind?")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
