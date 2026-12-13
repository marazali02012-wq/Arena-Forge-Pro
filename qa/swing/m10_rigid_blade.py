"""M10 isolated visual candidate: keep the painted sword rigid in the existing skin.
Source must be Astra's recovered Swing candidate. No pose, gameplay or atlas changes.
"""
from pathlib import Path
from hashlib import sha256
import sys
BASE='0372e5c31ea098215d5a94f1963cf17b1b5b2959a478cc018cef35391796c361'
OUT='11ca4706e78cfb16b174e9d7e84229922678351834e0723ea34e698a4e2d76ad'
EDITS=[
(b'"af37_kizil_duellocu":{"f":1,"atk":"slash","wh":"R","hd"',b'"af37_kizil_duellocu":{"afM10BladeRigid":true,"f":1,"atk":"slash","wh":"R","hd"'),
(b'function weightsAt(R,x,y){\n  const w=',b'function weightsAt(R,x,y){\n  // M10: the painted blade beyond the right hand is rigid, not cloth or leg skin.\n  if(R.afM10BladeRigid&&x>=144&&y>=140&&y<=216)return [WP[1],0,0,0,1,0,0,0];\n  const w=')]
def patch(data):
 assert sha256(data).hexdigest()==BASE
 before=data
 for a,b in EDITS:
  assert data.count(a)==1 and b not in data
  data=data.replace(a,b)
 assert sha256(data).hexdigest()==OUT
 rev=data
 for a,b in reversed(EDITS):
  assert rev.count(b)==1
  rev=rev.replace(b,a)
 assert rev==before
 return data
if __name__=='__main__':
 data=patch(Path(sys.argv[1]).read_bytes())
 with open(sys.argv[2],'xb') as f:f.write(data)
 print(sha256(data).hexdigest())
