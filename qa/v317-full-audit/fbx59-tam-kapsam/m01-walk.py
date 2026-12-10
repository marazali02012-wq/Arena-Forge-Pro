"""Apply source-sampled swing lift to the stock M01 2D rig only."""
from pathlib import Path
from hashlib import sha256
import json,sys,math
base,dst,source=map(Path,sys.argv[1:4]);expected=sys.argv[4]
raw=base.read_bytes();assert sha256(raw).hexdigest()==expected and not dst.exists()
data=json.loads(source.read_text())
samples=data['clips']['walk']['poses']
assert data['clips']['walk']['bones']==66 and len(samples)==16
lifts=[]
for name,start,end in [('foot_l',9,15),('foot_r',1,7)]:
 j=data['joints'].index(name);z=[p[j][2] for p in samples[start:end+1]]
 residual=[max(0,h-(z[0]+(z[-1]-z[0])*i/(len(z)-1))) for i,h in enumerate(z)]
 peak=max(residual);assert peak>.05
 lifts.append([round(v/peak,5) for v in residual])
lift_js=json.dumps(lifts,separators=(',',':')).encode()
src_a=b"function pose(K,st,env){\n  const R=K.rig,f=R.f,Hs=K.Hs,P=st.P,dt=env.dt;"
src_b=b"const afM01WalkFbxLift="+lift_js+b";\n"+src_a
needle=b"lift=Hl*Math.pow(Math.sin(Math.PI*u),.85);}"
rep=b"""lift=Hl*Math.pow(Math.sin(Math.PI*u),.85);
        if(K.name==='af37_kilicli_asker'&&!eng&&!env.stun&&!env.dead&&moving){
          const row=afM01WalkFbxLift[i],pos=u*(row.length-1),j=Math.min(row.length-2,Math.floor(pos));
          const sample=lerp(row[j],row[j+1],pos-j);
          lift=lerp(lift,Hl*sample,.65);
          st.afM01WalkFBX=true;
        }}"""
init=b"  const feet=[[0,0],[0,0]],feetA=[[0,0],[0,0]];"
assert raw.count(src_a)==1 and raw.count(init)==1
start=raw.index(init);end=raw.index(b"    /* v3.60.286",start)
gait=raw[start:end];assert gait.count(needle)==1
gait2=gait.replace(needle,rep).replace(init,init+b"\n  st.afM01WalkFBX=false;")
patched=raw[:start]+gait2+raw[end:]
patched=patched.replace(src_a,src_b)
assert patched.count(gait2)==1 and patched.count(src_b)==1
assert patched.replace(gait2,gait).replace(src_b,src_a)==raw
dst.write_bytes(patched);print(sha256(patched).hexdigest(),json.dumps(lifts),'byte exact rollback PASS')
