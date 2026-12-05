from PIL import Image
import sys
x,y=[Image.open(f).convert('RGBA') for f in sys.argv[1:]]
a=list(x.crop((0,0,256,256)).getdata());b=list(y.crop((0,0,256,256)).getdata());r=list(y.crop((256,0,512,256)).getdata())
q=[i for i,v in enumerate(r) if v[3]]
assert len(q)==940 and all(r[i]==a[i] for i in q)
assert sum(b[i][3]>0 for i in q)==428 and all(a[i]==b[i] for i,v in enumerate(r) if not v[3])
print('940 original RGBA, 428 repairs behind the blade, 0 outside changes')
