import sys,json
from PIL import Image
A,B=[Image.open(p).convert('RGBA') for p in sys.argv[1:]]
assert A.size==B.size==(512,256)
pixels=0
for y in range(256):
 for x in range(256):
  c,l,r=[img.getpixel(pos) for img,pos in [(A,(x,y)),(B,(x,y)),(B,(x+256,y))]]
  assert A.getpixel((x+256,y))[3]==0
  if r[3]:pixels+=1;assert c==r and not l[3]
  elif c[3]:assert l==c
  else:assert not l[3]
assert pixels==2044
print(json.dumps({'counts':{'original':2044,'lost':0,'copied':0,'rgbaChanged':0}}))
