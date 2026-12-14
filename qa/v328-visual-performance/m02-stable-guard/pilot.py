from pathlib import Path
from hashlib import sha256
import sys,json
raw=Path(sys.argv[1]).read_bytes();assert sha256(raw).hexdigest()=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
s=raw.decode();m='Object.assign(AF321_RIGS,';r=json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0]['af37_agir_zirhli'];old=json.dumps(r,separators=(',',':'));new=json.dumps({'afM02StableGuard':True,**r},separators=(',',':'));assert s.count(old)==1
key='  solve(K,P,st.M);\n  return st.M;';rep='''  solve(K,P,st.M);
  // M02: leave the shield arm and foot solver untouched; the painted blade
  // crosses the waist, so limit independent sword-arm distortion during attacks.
  if(R.afM02StableGuard&&!env.dead&&!env.stun&&st.wW<.15&&env.flash<=.02&&(hT<0||hT>=.2)&&hurt<.001){
    const w=clamp(Math.max(wA,P.bulkGrip?P.bulkGrip[8]:0)*2.8,0,1);
    for(const b of [UA[0],FA[0],WP[0]])for(let j=0;j<6;j++)st.M[b*6+j]=lerp(st.M[b*6+j],st.M[ROOT*6+j],w);
  }
  return st.M;''';assert s.count(key)==1
out=s.replace(old,new).replace(key,rep);assert out.replace(rep,key).replace(new,old)==s
with Path(sys.argv[2]).open('x',encoding='utf8') as f:f.write(out)
print(sha256(out.encode()).hexdigest(),len(out.encode()))
