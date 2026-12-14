"""Exact R4 M14 visual-only 2D coherent attack pilot; no product acceptance."""
from pathlib import Path
from hashlib import sha256
import sys,json
raw=Path(sys.argv[1]).read_bytes();assert sha256(raw).hexdigest()=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
s=raw.decode();m='Object.assign(AF321_RIGS,';r=json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0]['af37_samuray'];old=json.dumps(r,separators=(',',':'));new=json.dumps({'afM14Coherent':True,**r},separators=(',',':'));assert s.count(old)==1
key='  solve(K,P,st.M);\n  return st.M;';rep='''  solve(K,P,st.M);
  // M14: a painted blade crosses the waist; keep a coherent body on stationary attacks.
  // Existing normal/skill pose channels drive the visual movement; never change battle state.
  if(R.afM14Coherent&&!env.dead&&!env.stun&&st.wW<.15&&hurt<.001){
    const b=P.bulkGrip,phase=b?b[0]:tau,amount=b?b[8]:wA;
    if(phase!==null&&amount>.001){
      let q=phase;
      if(b&&afBulkRig[K.name].special){
        const cuts=afBulkRig[K.name].special.cuts;
        if(phase>=cuts[0]&&phase<=cuts[3])q=phase<cuts[1]?-1+(phase-cuts[0])/Math.max(.001,cuts[1]-cuts[0]):(phase-cuts[1])/Math.max(.001,cuts[3]-cuts[1]);
      }
      // Ground pivot, brief visible recoil and forward lean, no root displacement.
      const attack=q<0?lerp(-.09,.15,sstep(-.28,0,q)):lerp(.15,0,sstep(.08,.92,q));
      const w=clamp(amount*2.8,0,1),theta=f*attack,c=Math.cos(theta),ss=Math.sin(theta);
      const px=K.anchor[0],py=K.groundY;
      const flat=[c,ss,-ss,c,px-c*px+ss*py,py-ss*px-c*py];
      for(let i=0;i<NB;i++)for(let j=0;j<6;j++)st.M[i*6+j]=lerp(st.M[i*6+j],flat[j],w);
    }
  }
  return st.M;''';assert s.count(key)==1
out=s.replace(old,new).replace(key,rep);assert out.replace(rep,key).replace(new,old)==s
with Path(sys.argv[2]).open('x',encoding='utf8') as f:f.write(out)
print(sha256(out.encode()).hexdigest(),len(out.encode()))
