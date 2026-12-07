import base64,hashlib,json,sys
from pathlib import Path
src, atlas, rig, output=map(Path,sys.argv[1:])
a=src.read_bytes()
assert hashlib.sha256(a).hexdigest()=='28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687'
blob=atlas.read_bytes(); assert 500<len(blob)<40000 and blob[:4]==b'RIFF' and blob[8:12]==b'WEBP'
r=json.dumps(json.loads(rig.read_text()),separators=(',',':')).encode()
mark=b"function drawHero(u){\n"
hook=b"""// Stone Giant body-only rendering experiment; keep the original kind and damage logic.
const af317StoneBody='af317_tas_body_candidate';
let af317StoneAsked=false;
function af317StoneVisual(){
  if(!af317StoneAsked){
    af317StoneAsked=true;
    AF321.RIGS[af317StoneBody]="""+r+b""";
    AF321.register(af317StoneBody,'data:image/webp;base64,"""+base64.b64encode(blob)+b"""');
  }
  return AF321.get(af317StoneBody);
}
"""
cond=b"  if(K&&u._af205Boss&&typeof afp286EchoKind==='function')"
use=b"  if(K&&u.isRoster&&!u.isBoss&&!u._af205Boss&&u.enemyType!=='boss'&&u.heroType==='af37_tas_devi')K=af317StoneVisual()||K;\n"
assert a.count(mark)==a.count(cond)==1
b=a.replace(mark,hook+mark,1).replace(cond,use+cond,1)
assert b.replace(hook+mark,mark,1).replace(use+cond,cond,1)==a
output.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
