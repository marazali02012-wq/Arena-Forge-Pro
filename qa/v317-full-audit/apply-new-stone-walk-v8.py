"""Isolated V8: bounded planted-sole X correction on exact V7. No balance edits."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]); a=src.read_bytes()
assert src.resolve()!=dst.resolve()
assert hashlib.sha256(a).hexdigest()=='25ee6200bd45a9fc7e5b99c223abf1c9f7386d1b497a0b8fc08c95adc2f73dcc'
old=b'const V=AF321.view(K,x,y,k,fsVis*rig.f);st.V=V;st.K=K;'
extra=b'''
  // V8 QA candidate: preserve a planted contact at gait startup; only visual X.
  if(K.name==='af317_tas_body_candidate'&&Math.abs(V[0])>1e-6&&Math.abs(V[1])<1e-8){
    const allowed=st.wA<.10&&!env.stun&&st.hurt<.02;
    const prev=st._af317StartContact;
    const same=prev&&prev.K===K;
    const next={K,walk:st.wW,p:st.p,feet:[]};
    for(let i=0;i<2;i++){
      const bone=AF321.BONES.SH[i], phase=(st.p+i*.5)%1;
      const oldFoot=same?prev.feet[i]:null;
      if(!allowed||phase>=st.sf){next.feet.push(null);continue;}
      const toe=K.rig[i?'fR':'fL'][1]-8, points=[];
      for(const q of afp286Silh(K)){
        if(!(q[1]>toe&&[0,1,2,3].some(j=>q[2+j]===bone&&q[6+j]>=.5)))continue;
        let mx=0,my=0,w=0;
        for(let j=0;j<4;j++){
          const z=q[6+j];if(!z)continue;
          const t=AF321.apply(M,q[2+j]*6,q[0],q[1]);
          mx+=t[0]*z;my+=t[1]*z;if(q[2+j]===bone)w+=z;
        }
        const sx=V[0]*mx+V[2]*my+V[4],sy=V[1]*mx+V[3]*my+V[5];
        if(Number.isFinite(sx)&&Number.isFinite(sy)&&w>=.5)points.push({q,x:sx,y:sy,w});
      }
      const bottom=points.reduce((n,p)=>Math.max(n,p.y),-Infinity);
      const contact=points.filter(p=>bottom-p.y<=.75&&Math.abs(p.y-y)<=1.5);
      let dx=0;
      // Do not lock swing, attack, hit reactions, or idle. Fade before full gait.
      if(oldFoot&&contact.length&&st.wW>.12&&st.wW<.90&&st.wW>=prev.walk-1e-6){
        const ds=contact.filter(p=>oldFoot.has(p.q)).map(p=>(oldFoot.get(p.q)-p.x)/p.w).sort((a,b)=>a-b);
        if(ds.length){
          const mid=Math.floor(ds.length/2),median=ds.length%2?ds[mid]:(ds[mid-1]+ds[mid])*.5;
          const blend=Math.min(1,(st.wW-.12)/.24,(.90-st.wW)/.16);
          dx=Math.max(-1.75,Math.min(1.75,median))*Math.max(0,blend);
          M[bone*6+4]+=dx/V[0];
        }
      }
      next.feet.push(new Map(contact.map(p=>[p.q,p.x+dx*p.w])));
    }
    st._af317StartContact=allowed?next:null;
  }
'''
assert a.count(old)==1
b=a.replace(old,old+extra,1)
assert b.count(old+extra)==1 and b.replace(old+extra,old,1)==a
dst.write_bytes(b);print(hashlib.sha256(b).hexdigest())
