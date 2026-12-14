"""R4 playable QA candidate: two painted staff rigs only; all atlas bytes preserved."""
from pathlib import Path
from hashlib import sha256
import sys,json
raw=Path(sys.argv[1]).read_bytes();assert sha256(raw).hexdigest()=='92f365858a235b0d77a07d2877a8d4472dc599aa16c643d3e778abb4441c1e86'
s=raw.decode();m='Object.assign(AF321_RIGS,';rigs=json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0];edits=[]
for name,tag in [('af37_ates_buyucusu',41),('af37_isik_sifacisi',43)]:
 r=rigs[name];old=json.dumps(r,separators=(',',':'));assert s.count(old)==1
 new=json.dumps({'afStaffPlayable':tag,**r},separators=(',',':'));edits.append((old,new))
a='function weightsAt(R,x,y){\n';b=a+'''  // Exposed staff crowns and shaft segments, calibrated to the original painted atlas.
  if(R.afStaffPlayable===41&&((x>=169&&y>=49&&y<=115)||(y>115&&y<=226&&x>=Math.max(148,184-.16*y)&&Math.abs(x-(198-.21*y))<=7)))return [WP[1],0,0,0,1,0,0,0];
  if(R.afStaffPlayable===43&&((x>=151&&y>=46&&y<=112)||(y>112&&y<=229&&x>=144&&Math.abs(x-(177-.13*y))<=6)))return [WP[1],0,0,0,1,0,0,0];
''';edits.append((a,b))
a='    // M18 uses the painted blade in R.w, not a separate K.items quad.';b='''    // Keep the long staff upright instead of driving it through the caster's head.
    if(R.afStaffPlayable&&S==='R'){
      const h=R.hR,tip=R.w[0].c;
      const base=angOf(out,FA[i]*6,tip[0]-h[0],tip[1]-h[1]);
      const angle=wrap(base+th);th+=wrap(clamp(angle,-1.65,-1.05)-angle);
    }
'''+a;edits.append((a,b))
a='    if(P.wt[i]&&ax){const o=WP[i]*6';b="    if(P.wt[i]&&ax&&!(R.afStaffPlayable&&S==='R')){const o=WP[i]*6";edits.append((a,b))
out=s
for a,b in edits: assert out.count(a)==1;out=out.replace(a,b)
rev=out
for a,b in reversed(edits): assert rev.count(b)==1;rev=rev.replace(b,a)
assert rev==s
with Path(sys.argv[2]).open('x',encoding='utf8') as f:f.write(out)
print(sha256(out.encode()).hexdigest(),len(out.encode()))
