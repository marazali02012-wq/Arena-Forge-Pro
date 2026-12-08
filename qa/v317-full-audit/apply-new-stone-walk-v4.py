from pathlib import Path
import sys,hashlib
src,dst=map(Path,sys.argv[1:3])
a=src.read_bytes()
assert hashlib.sha256(a).hexdigest()=='3fb6fbb131adf8131d3f8d48954d1ce644e1a881bcc9df770c7a48a5eaffc57f'
p=b'const k=af321Scale(K,px),rig=K.rig;'
assert a.count(p)==1
s=b"""if(K.name==='af317_tas_body_candidate'&&!K._af317StoneWalk){
    afp286FootSole(K);
    const cloud=afp286Silh(K);
    K._af317StoneWalk=AF321.BONES.SH.map((bone,i)=>{
      const toe=K.rig[i?'fR':'fL'][1]-8;
      return cloud.filter(q=>q[1]>toe&&[0,1,2,3].some(j=>q[2+j]===bone&&q[6+j]>=.5)).sort((a,b)=>b[1]-a[1]).slice(0,12);
    });
  }
  """
b=a.replace(p,s+p)
p=b'const V=AF321.view(K,x,y,k,fsVis*rig.f);st.V=V;st.K=K;'
assert b.count(p)==1
s=b"""if(K._af317StoneWalk){
    let desired=0;
    if(st.wW>.72&&st.wA<.10&&!env.stun&&st.hurt<.02){
      let lowest=-1e9;
      for(let i=0;i<2;i++){
        const phase=(st.p+i*.5)%1;if(phase>=st.sf)continue;
        for(const q of K._af317StoneWalk[i])lowest=Math.max(lowest,afp286PosY(M,q));
      }
      if(lowest>-1e8)desired=Math.min(px*.03,Math.max(-px*.03,(K.anchor[1]-lowest)*k))*Math.min(1,(st.wW-.72)/.20);
    }
    const prev=st._af317GroundShift||0;
    const shift=prev+(desired-prev)*Math.min(1,Math.max(0,env.dt)*19);
    st._af317GroundShift=shift;
    if(Math.abs(shift)>.02)for(let i=0;i<AF321.NB;i++)M[i*6+5]+=shift/k;
  }
  """
b=b.replace(p,s+p)
p=b"st.S=S;st.run=run;st.sf=sf;st.cad=v/S;"
assert b.count(p)==1
b=b.replace(p,b"if(K.name==='af317_tas_body_candidate')S*=1.18;"+p)
p=b"const st=u._af321||(u._af321=AF321.newState());"
assert b.count(p)==1
b=b.replace(p,p+b"\n  if(K.name==='af317_tas_body_candidate'&&st.K!==K){st.S=0;st.lastX=null;st._af317GroundShift=0;}")
dst.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
