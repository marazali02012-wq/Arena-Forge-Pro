from pathlib import Path
import hashlib,sys,json
a,b=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=a.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='c5c7604a3ef35fefc72bdcf7d43fcc35326dfae9ca221a565cee83249d652df1'
ed=[]
def rep(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:140])
 s=s.replace(x,y,1);ed.append((x,y))
def add(x,p):rep(x,p+x)
add(' const m22BraceKeys=', ' const m23Keys='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
rep('m08Cell=-1, m22Key=null) {','m08Cell=-1, m22Key=null, m23Key=null) {')
add('   const bm = img.naturalWidth >= 1000 ? hdUse(img, type) : null;', '''   if(m23Key&&type==='afn_kehribar_sovalye'){
     const a=m23Keys[m23Key.k],i=Math.min(32,Math.floor(m23Key.q)),f=m23Key.q-i,A=a[i],B=a[Math.min(32,i+1)];
     const v=j=>A[j]+(B[j]-A[j])*f,base=feet*scale;
     ctx.translate(0,base);ctx.transform(1,0,v(0)+v(2)*.17,1-v(1),0,0);ctx.translate(0,-base);
   }
''')
rep('   const sprite = drawFrame(ctx, type, useSpecial', '''   const m23Key=type==='afn_kehribar_sovalye'?window.__afM23Pose?.(u,now):null;
   if(m23Key?.cut&&now-st.hurtAt>.071){state='attack';frame=3+Math.min(3,Math.floor((m23Key.q-7)/4));}
   const sprite = drawFrame(ctx, type, useSpecial''')
rep('m07Cell,m08Cell,m22Key);','m07Cell,m08Cell,m22Key,m23Key);')
add('let afM01ArcBudget=0;', (H/'amber.js').read_text()+'\n')
add("      if(f.card===afM22Kind&&f.k==='lib'", "      if(f.card===afM23Kind&&f.k==='ability_burst'&&afM23Amber(f,p))continue;\n")
rep('const labelX=f.card===afM22Kind?', 'const labelX=(f.card===afM23Kind||f.card===afM22Kind)?')
rep('  const redirected=d*.58;', '  const redirected=d*.58;let m23Cut=false;')
rep("    af285Dmg(guard,att,guard.atk*.48,true,'#ffe1a0');",
    "    const m23hp=att.hp;af285Dmg(guard,att,guard.atk*.48,true,'#ffe1a0');m23Cut=att.hp<m23hp;")
rep("  af285Effect(guard,'ability_burst',guard.x,.28,3,.55);",
    "  const fx=af285Effect(guard,'ability_burst',guard.x,.28,3,.55);\n  if(fx&&guard.heroType===afM23Kind){afM23Marks.set(fx,{u:guard,t:tgt,x:att.x,cut:m23Cut});afM23Hit.set(guard,{at:elapsed,cut:m23Cut});}")
rep("    af285Effect(u,'ability_burst',u.x,.5,3,.79);",
    "    const f=af285Effect(u,'ability_burst',u.x,.5,3,.79);if(f)afM23Marks.set(f,{u,t,open:true});")
add("  if(f.card===afM21Kind&&f.a===26&&(f.b|0)===0){",
 "  if(f.card===afM23Kind&&f.a===6&&(f.b|0)===0&&!af285Lite()&&afM23Sheet.has(f))return;\n")
add("    if(e.at==='body')AFP298_BODYFX.set(u,f);",
 "    if(f&&u.heroType===afM23Kind&&e.s===6&&c?.t?._af285CoverBy===u&&c.t._af285CoverUntil>elapsed)afM23Sheet.add(f);\n")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
