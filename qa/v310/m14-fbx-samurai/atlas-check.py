import sys,json
from PIL import Image
a,b=(Image.open(s).convert('RGBA') for s in sys.argv[1:])
assert a.size==b.size==(512,256)
w=[0,0];under=0
for y in range(256):
 for x in range(256):
  p=a.getpixel((x,y));body=b.getpixel((x,y));weapon=b.getpixel((x+256,y))
  assert not a.getpixel((x+256,y))[3]
  if weapon[3]:
   w[int(x>=176)]+=1
   assert p==weapon
   if body[3]:under+=1;assert x<=152 and x<176
  else:assert body==p or not body[3] and not p[3]
assert w==[881,394]
print(json.dumps({'rigid_original_rgba_pixels':w,'hidden_armor_rebuilt_pixels':under,'other_body_rgba_changes':0}))
