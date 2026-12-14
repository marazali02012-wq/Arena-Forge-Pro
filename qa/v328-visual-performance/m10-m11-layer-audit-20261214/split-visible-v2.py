"""Offline visible weapon separation feasibility, no hidden pixels generated."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,hashlib
root=Path(__file__).parent
POLYS={
 'af37_kizil_duellocu':[[(145,147),(154,147),(156,156),(184,173),(213,186),(231,205),(227,207),(199,203),(155,180),(143,174),(143,165),(148,160)]],
 'af37_dovus_ustasi':[[(157,137),(162,130),(166,120),(171,109),(175,99),(177,82),(191,77),(201,79),(205,87),(203,101),(194,111),(181,138),(178,141)],[(152,153),(168,153),(164,160),(158,174),(153,179),(148,178),(146,170),(150,160)]]
}
for name,polys in POLYS.items():
 raw=(root/(name+'.rgba')).read_bytes();a=np.frombuffer(raw,dtype=np.uint8).reshape(256,512,4).copy();left=a[:,:256].copy();assert not a[:,256:,3].any()
 mask=Image.new('L',(256,256));d=ImageDraw.Draw(mask)
 for p in polys:d.polygon(p,fill=255)
 m=(np.asarray(mask)>0)&(left[:,:,3]>0);a[:,256:][m]=left[m];a[:,:256][m]=0
 assert np.array_equal(np.where(m[:,:,None],a[:,256:],a[:,:256]),left)
 (root/(name+'.split.rgba')).write_bytes(a.tobytes());ys,xs=np.where(m);print(name,int(m.sum()),[int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)],hashlib.sha256(raw).hexdigest())
 # Inspect only; not a new character drawing or accepted atlas.
 pic=Image.new('RGBA',(768,256),(75,75,75,255));
 for i,arr in enumerate([left,a[:,:256],a[:,256:]]):pic.alpha_composite(Image.fromarray(arr),(i*256,0))
 pic.convert('RGB').resize((1152,384)).save(root/(name+'.split.png'))
