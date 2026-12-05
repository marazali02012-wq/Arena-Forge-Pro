import sys,json
from PIL import Image
a,b=(Image.open(x).convert("RGBA") for x in sys.argv[1:])
assert a.size==b.size==(512,256)
n=0
for y in range(256):
 for x in range(256):
  p=a.getpixel((x,y));body=b.getpixel((x,y));weapon=b.getpixel((x+256,y))
  assert a.getpixel((x+256,y))[3]==0
  if weapon[3]:
   assert p==weapon and body[3]==0
   n+=1
  else: assert p==body or p[3]==body[3]==0
assert n==3164
print(json.dumps(dict(originalRigidAxePixels=n,otherVisibleSpritePixelsChanged=0)))
