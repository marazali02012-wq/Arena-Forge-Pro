from PIL import Image
import sys
a,b=[Image.open(f).convert('RGBA') for f in sys.argv[1:]]
orig=list(a.crop((0,0,256,256)).getdata())
body=list(b.crop((0,0,256,256)).getdata())
rig=list(b.crop((256,0,512,256)).getdata())
mask=[i for i,p in enumerate(rig) if p[3]]
assert len(mask)==2799
assert all(rig[i]==orig[i] for i in mask)
assert all(orig[i]==body[i] for i in range(len(body)) if not rig[i][3])
assert sum(body[i][3]>0 for i in mask)==922
print('2799 exact source RGBA, 922 hidden area repairs, 0 outside pixel changes')
