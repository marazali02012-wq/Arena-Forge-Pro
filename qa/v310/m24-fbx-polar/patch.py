from pathlib import Path
import json,hashlib,sys
a,b=map(Path,sys.argv[1:]);p=Path(__file__).parent;raw=a.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='73f7137f71a7667dcdc5925dab5eb9444285547005bd8d7aff3532abe24fe3a9'
ed=[]
def rep(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:145]);s=s.replace(x,y,1);ed.append((x,y))
def add(x,y):rep(x,y+x)
add(" const m23Keys=", ' const m24Keys='+json.dumps(json.loads((p/'keys.json').read_text()),separators=(',',':'))+';\n')
rep('m22Key=null, m23Key=null) {','m22Key=null, m23Key=null, m24Key=null) {')
add("   const bm = img.naturalWidth >= 1000 ? hdUse(img, type) : null;",'''   if(m24Key&&type==='afn_kutup_kiricisi'&&state==='attack'){
     const k=m24Keys[m24Key.k],q=Math.max(0,Math.min(32,m24Key.q)),i=Math.floor(q),t=q-i;
     const v=j=>k[i][j]+(k[Math.min(32,i+1)][j]-k[i][j])*t,base=feet*scale;
     ctx.translate(0,base);ctx.transform(1,0,v(0),1-v(1),0,0);ctx.translate(0,-base);
   }
''')
add("   const sprite = drawFrame(ctx, type, useSpecial",'''   const m24Key=type==='afn_kutup_kiricisi'&&!hurtRecent?window.__afM24Pose?.(u,now,attackAge,recovery,realWind):null;
   if(m24Key&&state==='attack'&&Number.isInteger(m24Key.f))frame=m24Key.f;
''')
rep('m07Cell,m08Cell,m22Key,m23Key);','m07Cell,m08Cell,m22Key,m23Key,m24Key);')
add('let afM01ArcBudget=0;', (p/'polar.js').read_text()+'\n')
add("      if(f.card===afM23Kind&&f.k==='ability_burst'", "      if(f.card===afM24Kind&&f.k==='lib'&&afM24Ground(f,p))continue;\n")
rep("const labelX=(f.card===afM23Kind||f.card===afM22Kind)?","const labelX=(f.card===afM24Kind||f.card===afM23Kind||f.card===afM22Kind)?")
rep("    af285LibEmit(u,'fx_302_ice',u.x+dir*.045,u.lane,.72,0,15,1.55);",
    "    afM24Lands.set(u,{c});\n    const f=af285LibEmit(u,'fx_302_ice',u.x+dir*.045,u.lane,.72,0,15,1.55);if(f)afM24Fx.set(f,{x:u.x});")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
