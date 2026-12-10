"""Append FBX-sampled upper-body idle angles to the verified M01 gait candidate."""
from pathlib import Path
from hashlib import sha256
import json,math,sys
base,dst,source=map(Path,sys.argv[1:4]); expected=sys.argv[4]
raw=base.read_bytes()
assert sha256(raw).hexdigest()==expected and not dst.exists()
data=json.loads(source.read_text()); clip=data['clips']['idle']
assert clip['fps']==30 and clip['bones']==66 and len(clip['poses'])==16
joints=data['joints']; poses=clip['poses']
def angle(a,b):
    ia,ib=map(joints.index,(a,b))
    vs=[math.degrees(math.atan2(p[ia][1]-p[ib][1],p[ia][2]-p[ib][2])) for p in poses]
    assert vs[0]==vs[-1]
    centre=sum(vs[:-1])/(len(vs)-1)
    return [round(max(-1.2,min(1.2,v-centre)),5) for v in vs]
rows=[angle('Head','neck_01'),angle('neck_01','spine_03')]
assert all(max(row)-min(row)>.03 for row in rows)
period=(clip['end']-clip['start'])/clip['fps']
needle=b'  // gait\n  const wW=st.wW,run=st.run,sf=st.sf,Sx=st.S;'
anchor=b'function pose(K,st,env){'
assert raw.count(needle)==raw.count(anchor)==1
assert raw.count(b'const afM01WalkFbxLift=')==1
decl=b'const afM01IdleFbxAngles='+json.dumps(rows,separators=(',',':')).encode()+b';\n'+anchor
code=b"""  st.afM01IdleFBX=false;
  if(K.name==='af37_kilicli_asker'&&!moving&&!eng&&!env.stun&&!env.dead
    &&st.wW<.015&&st.wA<.015&&st.wE<.015&&hurt<.001){
    const cycle=PERIOD,phase=(((t-st.born+st.stunPh)%cycle)+cycle)%cycle/cycle;
    const pos=phase*(afM01IdleFbxAngles[0].length-1),j=Math.floor(pos);
    const sample=row=>lerp(row[j],row[Math.min(j+1,row.length-1)],pos-j);
    head+=.82*(sample(afM01IdleFbxAngles[0])+br*.35);
    lean+=.82*(sample(afM01IdleFbxAngles[1])-br*.5);
    st.afM01IdleFBX=true;
  }
""".replace(b'PERIOD',str(period).encode())
new=raw.replace(anchor,decl).replace(needle,code+needle)
assert new.replace(decl,anchor).replace(code+needle,needle)==raw
dst.write_bytes(new)
print(sha256(new).hexdigest(), 'FBX idle angles', rows, 'byte exact rollback PASS')
