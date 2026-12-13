"""M11 second stage. Only apply together with m11_staff.py; intermediate is RED."""
from pathlib import Path
from hashlib import sha256
import sys
from m11_staff import patch as stage1
BASE='bb79083086abe02135f7f27fc015ff944e8b42854003a4b59f90abc5ebb057ce'
OUT='0fde819a0fb7cdf1d234bcc638d8c16e3e327e4b556cfe2118305cc0b6a4f5db'
EDITS=[(b'''    if(R.afM11Staff&&S==='R'&&P.m11SwingW>0){
      const h=R.hR,tip=R.w[0].c,o=FA[i]*6;
      th=wrap(P.m11Swing-angOf(out,o,tip[0]-h[0],tip[1]-h[1]))*P.m11SwingW;
    }
''',b'''    if(R.afM11Staff&&S==='R'){
      const h=R.hR,tip=R.w[0].c,o=FA[i]*6;
      const restAngle=angOf(out,o,tip[0]-h[0],tip[1]-h[1]);
      if(P.m11SwingW>0)th=wrap(P.m11Swing-restAngle)*P.m11SwingW;
      const target=restAngle+th,prev=Number.isFinite(P.m11Angle)?P.m11Angle:target;
      const step=18*clamp(P.m11Dt||0,0,.05);
      P.m11Angle=wrap(prev+clamp(wrap(target-prev),-step,step));
      th=wrap(P.m11Angle-restAngle);
    }
'''),(b'  if(R.afM11Staff){\n    P.m11SwingW=0;',b'  if(R.afM11Staff){\n    P.m11Dt=dt;P.m11SwingW=0;')]
def patch(raw):
 data=stage1(raw);assert sha256(data).hexdigest()==BASE
 intermediate=data
 for a,b in EDITS:
  assert data.count(a)==1 and b not in data
  data=data.replace(a,b)
 assert sha256(data).hexdigest()==OUT
 rev=data
 for a,b in reversed(EDITS):
  assert rev.count(b)==1
  rev=rev.replace(b,a)
 assert rev==intermediate
 return data
if __name__=='__main__':
 data=patch(Path(sys.argv[1]).read_bytes())
 with open(sys.argv[2],'xb') as f:f.write(data)
 print(sha256(data).hexdigest())
