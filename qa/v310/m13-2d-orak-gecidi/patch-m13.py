#!/usr/bin/env python3
"""M13: original axe layers, readable torso sweep and on-contact reactions."""
from pathlib import Path
import base64,hashlib,sys
source,out=map(Path,sys.argv[1:]);old=source.read_bytes()
assert hashlib.sha256(old).hexdigest()=='5920d81254b7eafd334ddfff1314c1a1d9300e96521860372ed7c2d1427968a6'
s=old.decode(); undo=[]
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);undo.append((b,a))
edit("  spearSecond:{life:.28,kick:.101,lean:.247,down:.047,p:5},","""  spearSecond:{life:.28,kick:.101,lean:.247,down:.047,p:5},
  axeSweep:{life:.30,kick:.121,lean:.286,down:.037,p:4},""")
edit("  else if(special&&id==='af37_dovus_ustasi_ii')name=afM12Contact.get(source)?.second===elapsed?'spearSecond':'spearFirst';","""  else if(special&&id==='af37_dovus_ustasi_ii')name=afM12Contact.get(source)?.second===elapsed?'spearSecond':'spearFirst';
  else if(special&&id==='af37_elit_kadin_savasci')name='axeSweep';""")
edit('"w":[{"h":"R","t":"axe","p":[[150,160],[178,150],[200,138]],"r":6,"c":[210,140],"cr":22}]',
     '"w":[{"h":"R","t":"axe","p":[[172,150],[192,133],[213,116]],"r":6,"c":[213,130],"cr":22,"box":[166,104,232,178]}]')
atlas=Path(__file__).with_name('m13-split.webp').read_bytes()
assert hashlib.sha256(atlas).hexdigest()=='303dc3946a6a0b2d9714b9d4be525c9e3915427f0d04e9d7b9b62e8a4ab95a75'
data='data:image/webp;base64,'+base64.b64encode(atlas).decode()
edit("  if(name==='af37_cuce_savasci')src=", "  if(name==='af37_elit_kadin_savasci')src='"+data+"';\n  if(name==='af37_cuce_savasci')src=")
edit("const STYLE={\n m12Spear:", """const STYLE={
 m13Axe:{W:.38,R:.28,keys:[
    [-1,0,0,0,0,0,0,N,0,0,0],
    [-.60,-.017,.018,-10,-6,42,-42,-111,11,-4,0],
    [-.16,-.030,.026,-16,-7,58,-79,-122,17,-9,0],
    [0,.089,.025,19,6,13,-16,16,15,4,0],
    [.26,.077,.035,17,5,8,-12,46,17,7,0],
    [.61,.016,.014,5,1,2,-5,32,6,2,0],
    [1,0,0,0,0,0,0,N,0,0,0]]},
 m12Spear:""")
edit("  const S=env.m12Spear?STYLE.m12Spear:", "  const S=env.m13Axe?STYLE.m13Axe:env.m12Spear?STYLE.m12Spear:")
edit("  env.m12Second=P.pose.m12Second===true;","""  env.m12Second=P.pose.m12Second===true;
  env.m13Axe=P.pose.m13Axe===true;""")
edit("AF285_DEFS.af37_elit_kadin_savasci={","""const afM13AxeSwing=new WeakSet();
AF285_DEFS.af37_elit_kadin_savasci={""")
edit("  check(u){return af285Front(u,unitAttackRange(u)+.045).length>0;},\n  impact(u){",
     "  check(u){return af285Front(u,unitAttackRange(u)+.045).length>0;},\n  impact(u,c){\n    afM13AxeSwing.add(c);")
edit("""  pose(s,p){
    if(s===AF285_WIND)return {dx:-.025*af285Ease(p),dy:.02*p,tau:-1+.95*p};
    if(s===AF285_CAST)return {dx:-.025+.08*p,dy:.02,tau:p*.55};
    return {dx:.055*(1-p),dy:.02*(1-p),tau:.55+.45*p};
  },
  vis:{wind:'axe_wind',cast:null,rec:null}""","""  pose(s,p,u){
    if(u._afBattleGhost)return null;
    if(s===AF285_WIND)return {m13Axe:true,tau:-1+.84*af285Ease(Math.min(1,p/.82))};
    if(s===AF285_CAST)return {m13Axe:true,tau:-.16+.10*af285Ease(p)};
    const c=u._af285C;
    return c&&afM13AxeSwing.has(c)?{m13Axe:true,tau:p}:{tau:null};
  },
  vis:{wind:'axe_wind',cast:null,rec:null}""")
z=s
for b,a in reversed(undo):
 assert z.count(b)==1,b
 z=z.replace(b,a,1)
assert z.encode()==old
out.write_bytes(s.encode())
print(hashlib.sha256(out.read_bytes()).hexdigest())
