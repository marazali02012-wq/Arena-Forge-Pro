from pathlib import Path
import json,hashlib,sys
a,b=map(Path,sys.argv[1:]);p=Path(__file__).parent;raw=a.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='94bb49eb979072c8adac39bf37cec3c15ad7f3f78366cd3cb95b7d4d39cfecc1'
ed=[]
def rep(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:145]);s=s.replace(x,y,1);ed.append((x,y))
def add(x,y):rep(x,y+x)
add(' const m24Keys=', ' const m25Keys='+json.dumps(json.loads((p/'keys.json').read_text()),separators=(',',':'))+';\n')
rep('m23Key=null, m24Key=null) {','m23Key=null, m24Key=null, m25Key=null) {')
add("   const bm = img.naturalWidth >= 1000 ? hdUse(img, type) : null;",'''   if(m25Key&&type==='afn_ocak_dovucusu'&&state==='attack'){
     const k=m25Keys[m25Key.k],q=Math.max(0,Math.min(k.length-1,m25Key.q)),i=Math.floor(q),t=q-i;
     const v=j=>k[i][j]+(k[Math.min(k.length-1,i+1)][j]-k[i][j])*t,base=feet*scale;
     ctx.translate(0,base);ctx.transform(1,0,v(0),1-v(1),0,0);ctx.translate(0,-base);
   }
''')
add('   const sprite = drawFrame(ctx, type, useSpecial', '''   const m25Key=type==='afn_ocak_dovucusu'&&!hurtRecent?window.__afM25Pose?.(u,now,attackAge,recovery,realWind):null;
   if(m25Key&&state==='attack'&&Number.isInteger(m25Key.f))frame=m25Key.f;
''')
rep('m08Cell,m22Key,m23Key,m24Key);','m08Cell,m22Key,m23Key,m24Key,m25Key);')
add('let afM01ArcBudget=0;', (p/'forge.js').read_text()+'\n')
add("      if(f.card===afM24Kind&&f.k==='lib'", "      if(f.card===afM25Kind&&f.k==='lib'&&afM25Draw(f,p))continue;\n")
rep("const labelX=(f.card===afM24Kind||","const labelX=(f.card===afM25Kind||f.card===afM24Kind||")
rep("""    for(const t of af285Allies(u,.145).sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x)).slice(0,4))af327Timed(t,'_af285Forge','_af285ForgeUntil',1.18,3);
    const t=c.t;
    if(af285ValidTarget(u,t,.145)){
      af285Dmg(u,t,u.atk*.56,true,'#ffb36a');
      af285Burn(u,t,u.atk*.17,2.25);
    }
    af285LibEmit(u,'fx_302_forge',u.x,u.lane,.72,0,15,1.37);""","""    const buffs=[];let hit=null;
    for(const t of af285Allies(u,.145).sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x)).slice(0,4))
      if(af327Timed(t,'_af285Forge','_af285ForgeUntil',1.18,3))buffs.push(t);
    const t=c.t;
    if(af285ValidTarget(u,t,.145)){
      const before=t.dots?.burn?.until||0, hp=af285Dmg(u,t,u.atk*.56,true,'#ffb36a');
      af285Burn(u,t,u.atk*.17,2.25);
      if(hp>0||(t.dots?.burn?.until||0)>before)hit=t;
    }
    afM25Impacts.set(u,c);
    const f=af285LibEmit(u,'fx_302_forge',u.x,u.lane,.72,0,15,1.37);if(f)afM25Fx.set(f,{buffs,hit,hitX:hit?.x});""")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
