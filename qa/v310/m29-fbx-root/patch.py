from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='74528810f58fb7e60bf58fae8eb95853292421c77a1a1c31b35ea41ba5210005'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i(' const m25Keys=', ' const m29Keys='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('m24Key=null, m25Key=null) {','m24Key=null, m25Key=null, m29Key=null) {')
i("   const bm = img.naturalWidth >= 1000 ? hdUse(img, type) : null;",'''   if(m29Key&&type==='afn_kok_titani'&&state==='attack'){
     const k=m29Keys[m29Key.k],q=Math.max(0,Math.min(k.length-1,m29Key.q)),i=Math.floor(q),t=q-i;
     const v=j=>k[i][j]+(k[Math.min(k.length-1,i+1)][j]-k[i][j])*t,base=feet*scale;
     ctx.translate(0,base);ctx.transform(1,0,v(0),1-v(1),0,0);ctx.translate(0,-base);
   }
''')
i('   const sprite = drawFrame(ctx, type, useSpecial', '''   const m29Key=type==='afn_kok_titani'&&!hurtRecent?window.__afM29Pose?.(u,now,attackAge,recovery,realWind):null;
   if(m29Key&&state==='attack'&&Number.isInteger(m29Key.f))frame=m29Key.f;
''')
e('m08Cell,m22Key,m23Key,m24Key,m25Key);','m08Cell,m22Key,m23Key,m24Key,m25Key,m29Key);')
i('let afM01ArcBudget=0;', (H/'root.js').read_text()+'\n')
i("      if(f.card===afM26Kind&&f.k==='lib'", "      if(f.card===afM29Kind&&f.k==='lib'&&afM29Draw(f,p))continue;\n")
e("const labelX=(f.card===afM28Kind||","const labelX=(f.card===afM29Kind||f.card===afM28Kind||")
e("""  onCast(u,c){af285LibEmit(u,'fx_vines12',c.x,u.lane,this.cast,0,3,1.28);},
  impact(u,c){
    for(const t of af285Foes(u,u.lane,c.x,.11).sort((a,b)=>Math.abs(a.x-c.x)-Math.abs(b.x-c.x)).slice(0,4))
      if(af264Root(t,1.2))af285LibEmit(u,'fx_vines12',t.x,u.lane,.60,4,11,1.42);
  }""","""  onCast(u,c){const f=af285LibEmit(u,'fx_vines12',c.x,u.lane,this.cast,0,3,1.28);if(f)afM29Fx.set(f,{t:null});},
  impact(u,c){
    afM29AtImpact.set(u,c);afM29Count.set(c,0);
    for(const t of af285Foes(u,u.lane,c.x,.11).sort((a,b)=>Math.abs(a.x-c.x)-Math.abs(b.x-c.x)).slice(0,4))
      if(af264Root(t,1.2)){afM29Count.set(c,afM29Count.get(c)+1);const f=af285LibEmit(u,'fx_vines12',t.x,u.lane,.60,4,11,1.42);if(f)afM29Fx.set(f,{t});}
  }""")
i("  const lava=u?.heroType===afM28Kind&&when==='impact';","""  if(u?.heroType===afM29Kind&&when==='impact'&&c&&afM29Count.has(c)&&(!af285Lite()||afM29Count.get(c)===0))return;
""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
