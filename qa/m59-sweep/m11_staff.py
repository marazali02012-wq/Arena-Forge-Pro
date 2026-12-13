"""Isolated M11 visual candidate, Claude exact 8b4465ad input. No gameplay edits."""
from pathlib import Path
from hashlib import sha256
import sys
BASE='8b4465add249cdb6dd7f98554e9d1491fbb6fce31636f64c5de0bdbe307603b1'
OUT='bb79083086abe02135f7f27fc015ff944e8b42854003a4b59f90abc5ebb057ce'
EDITS=[
(b'"af37_dovus_ustasi":{"f":1,', b'"af37_dovus_ustasi":{"afM11Staff":true,"f":1,'),
(b'function weightsAt(R,x,y){\n', b'function weightsAt(R,x,y){\n  if(R.afM11Staff&&y>=72&&y<=180&&x>=Math.max(144,224-.5*y))return [WP[1],0,0,0,1,0,0,0];\n'),
(b"    mulRot(out,WP[i]*6,out,FA[i]*6,R['h'+S][0],R['h'+S][1],th);", b"""    if(R.afM11Staff&&S==='R'&&P.m11SwingW>0){
      const h=R.hR,tip=R.w[0].c,o=FA[i]*6;
      th=wrap(P.m11Swing-angOf(out,o,tip[0]-h[0],tip[1]-h[1]))*P.m11SwingW;
    }
    mulRot(out,WP[i]*6,out,FA[i]*6,R['h'+S][0],R['h'+S][1],th);"""),
(b'  if(!isNaN(phiW))P.phi[W_]=phiW;', b'''  if(R.afM11Staff){
    P.m11SwingW=0;
    const phase=P.bulkGrip?P.bulkGrip[0]:tau;
    const w=P.bulkGrip?P.bulkGrip[8]:wA;
    if(!env.dead&&!env.stun&&phase!==null&&w>.001){
      P.m11SwingW=w;
      const rest=-65,wind=-89,hit=12,follow=29;
      P.m11Swing=(phase<-.32?lerp(rest,wind,sstep(-1,-.32,phase)):phase<0?lerp(wind,hit,sstep(-.32,0,phase)):phase<.25?lerp(hit,follow,sstep(0,.25,phase)):lerp(follow,rest,sstep(.25,1,phase)))*D2R;
      thr=0;
    }
  }
  if(!isNaN(phiW))P.phi[W_]=phiW;''')]
def patch(raw):
 assert sha256(raw).hexdigest()==BASE
 data=raw
 for a,b in EDITS:
  assert data.count(a)==1 and b not in data
  data=data.replace(a,b)
 assert sha256(data).hexdigest()==OUT
 rev=data
 for a,b in reversed(EDITS):
  assert rev.count(b)==1
  rev=rev.replace(b,a)
 assert rev==raw
 return data
if __name__=='__main__':
 data=patch(Path(sys.argv[1]).read_bytes())
 with open(sys.argv[2],'xb') as f:f.write(data)
 print(sha256(data).hexdigest())
