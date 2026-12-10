"""Only M01's incoming nonlethal HP-loss animation; keep position, time and graves."""
from pathlib import Path
from hashlib import sha256
import math,sys,json
base,out,source=map(Path,sys.argv[1:4])
raw=base.read_bytes();assert sha256(raw).hexdigest()==sys.argv[4] and not out.exists()
data=json.loads(source.read_text());clip=data['clips']['hurt'];p=clip['poses'];names=data['joints']
assert clip['bones']==66 and len(p)==16
def angles(a,b,cap):
    ia,ib=[names.index(k) for k in (a,b)]
    curve=[math.degrees(math.atan2(r[ia][1]-r[ib][1],r[ia][2]-r[ib][2])) for r in p]
    end=sum(curve[-3:])/3
    residual=[x-end for x in curve];peak=max(map(abs,residual));assert peak>.5
    vals=[round(cap*v/peak,5) for v in residual];vals[-1]=0
    return vals
rows=[angles('Head','neck_01',2.8),angles('neck_01','spine_03',2.2)]
anchor=b'function pose(K,st,env){'
decl=b'const afM01OwnHurtAngles='+json.dumps(rows,separators=(',',':')).encode()+b';\n'+anchor
event=b'  // ---- hurt detection ----\n'
add=event+b"""  if(K.name==='af37_kilicli_asker'&&Number.isFinite(env.hp)){
    if(st.lastHp!==undefined&&env.hp<st.lastHp-.001&&env.hp>0&&!env.dead)st.afM01OwnHurtAt=env.t;
    if(env.dead||env.hp<=0)st.afM01OwnHurtAt=undefined;
  }
"""
stock=b'  if(hurt>0){dx-=.035*hurt;lean-=8*hurt;head-=10*hurt;arm[0]-=7*hurt;arm[1]-=7*hurt;}'
patch=stock+b"""
  st.afM01OwnHurtFBX=false;
  const dh=env.t-st.afM01OwnHurtAt;
  if(K.name==='af37_kilicli_asker'&&!env.dead&&!env.stun&&!eng&&dh>=0&&dh<.18){
    const p=dh/.18*(afM01OwnHurtAngles[0].length-1),i=Math.floor(p);
    const sample=row=>lerp(row[i],row[i+1],p-i);
    lean+=8*hurt+sample(afM01OwnHurtAngles[1]);
    head+=10*hurt+sample(afM01OwnHurtAngles[0]);
    st.afM01OwnHurtFBX=true;
  }
"""
for a in (anchor,event,stock):assert raw.count(a)==1,a
new=raw.replace(anchor,decl).replace(event,add).replace(stock,patch)
assert new.replace(decl,anchor).replace(add,event).replace(patch,stock)==raw
out.write_bytes(new)
print(sha256(new).hexdigest(),rows,'exact rollback PASS')
