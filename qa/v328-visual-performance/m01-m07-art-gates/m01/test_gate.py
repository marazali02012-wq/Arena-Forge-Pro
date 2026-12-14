from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,tempfile,json
P=Path(__file__).parent
g=json.loads((P/'guide.json').read_text())
def go(*args):return subprocess.run(['python',str(P/'accept.py'),*map(str,args)],capture_output=True,text=True)
assert go().returncode==0
with tempfile.TemporaryDirectory() as name:
 p=Path(name)
 for v in g['view_labels']:
  (p/v).mkdir()
  for l in g['plates']:
   im=Image.new('RGBA',(256,256));ImageDraw.Draw(im).rectangle((35,35,198,239), fill=(0,100,150,255));im.save(p/v/(l+'.png'))
 a={v:dict(g['anchors_px']) for v in g['view_labels']}
 f=p/'registration.json';f.write_text(json.dumps(a))
 assert go(p).returncode==0
 t=p/'side'/'torso-underlap.png';image=Image.open(t).copy()
 Image.new('RGBA',(256,256)).save(t)
 assert go(p).returncode!=0
 image.save(t)
 a['side']['swordGrip']=[82,152];f.write_text(json.dumps(a))
 assert go(p).returncode!=0
print('4/4: guide, registration fixture, blank plate rejection, shifted grip rejection.')
