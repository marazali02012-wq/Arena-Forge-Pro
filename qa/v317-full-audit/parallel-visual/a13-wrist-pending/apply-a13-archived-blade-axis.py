from pathlib import Path
from hashlib import sha256
import sys,json
p,q=map(Path,sys.argv[1:3]);b=p.read_bytes(); assert p.resolve()!=q.resolve() and sha256(b).hexdigest()==sys.argv[3]
rid=b'"af37_iskelet_savasci":';a=b.index(rid+b'{"m":16')+len(rid)
a13,_=json.JSONDecoder().raw_decode(b[a:a+3000].decode(errors='replace'))
rg=b.index(rid+b'{"f":1')+len(rid);raw,_=json.JSONDecoder().raw_decode(b[rg:rg+1300].decode(errors='replace'))
assert raw['wh']=='L' and raw['w'][0]['h']=='L' and raw['w'][0]['p'][-1]==[71,125] and raw['hL']==[88.0,167.0]
assert set(a13)=={'m','model','normal'} and len(a13['normal'])==14
point=b"    mulRot(out,WP[i]*6,out,FA[i]*6,R['h'+S][0],R['h'+S][1],th);"
add=b"""    // A13 normal-only archived wrist rotation, around the original hand pivot.
    if(K.name==='af37_iskelet_savasci'&&R.wh===S&&P.bulkGrip){
      const q=P.bulkGrip,ph=q[3]*D2R,h=R['h'+S],b=R.w[0].p;
      const tip=b[b.length-1],dx=tip[0]-h[0],dy=tip[1]-h[1];
      const target=Math.atan2(Math.sin(ph),Math.cos(ph)*R.f);
      th+=wrap(target-(angOf(out,FA[i]*6,dx,dy)+th))*clamp(q[8],0,1);
    }
"""+point
assert b.count(point)==1 and b.count(add)==0
n=b.replace(point,add,1)
assert n.count(add)==1 and n.replace(add,point,1)==b
q.write_bytes(n);print(sha256(n).hexdigest(),len(n),'exact rollback')
