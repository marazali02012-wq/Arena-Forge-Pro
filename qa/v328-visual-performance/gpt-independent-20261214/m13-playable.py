"""M13 playable-first pilot: original art, rigid outer axe, actual wrist, conservative swing."""
from pathlib import Path
from hashlib import sha256
import json,sys
sha=lambda b:sha256(b).hexdigest()
raw=Path(sys.argv[1]).read_bytes();assert sha(raw)=='948c4b4a6aaf923f60fafb317993f33e914ece5dfff81af33873dff90d1fb20c'
s=raw.decode();m='Object.assign(AF321_RIGS,';r=json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0]['af37_elit_kadin_savasci'];old=json.dumps(r,separators=(',',':'));assert s.count(old)==1 and r['hR']==[178.0,150.0]
r={'afM13RigidAxe':True,**r};r['hR']=[169.0,150.0];new=json.dumps(r,separators=(',',':'))
a='function weightsAt(R,x,y){\n';b=a+'  // The exposed axe head and shaft follow the original right-hand bone; keep all other skin weights.\n  if(R.afM13RigidAxe&&x>=172&&y>=100&&y<=180)return [WP[1],0,0,0,1,0,0,0];\n'
c='    // M18 uses the painted blade in R.w, not a separate K.items quad.';d='''    // M13: avoid swinging the exposed painted axe back across the face or torso.
    if(R.afM13RigidAxe&&S==='R'){
      const h=R.hR,tip=R.w[0].c;
      const base=angOf(out,FA[i]*6,tip[0]-h[0],tip[1]-h[1]);
      const angle=wrap(base+th);th+=wrap(clamp(angle,-.25,.45)-angle);
    }
'''+c
assert s.count(a)==s.count(c)==1;out=s.replace(old,new).replace(a,b).replace(c,d);assert out.replace(d,c).replace(b,a).replace(new,old)==s
assert sha(out.encode())=='92f365858a235b0d77a07d2877a8d4472dc599aa16c643d3e778abb4441c1e86'
with Path(sys.argv[2]).open('x',encoding='utf8') as f:f.write(out)
print(sha(out.encode()),len(out.encode()))
