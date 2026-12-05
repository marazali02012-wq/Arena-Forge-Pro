from PIL import Image
import sys
src,dst=sys.argv[1:]
im=Image.open(src).convert('RGBA');a=im.getchannel('A')
l,t,r,b=a.point(lambda x:255 if x>20 else 0).getbbox()
im=im.crop((l-13,t-13,r+13,b+13))
im.thumbnail((112,224),Image.Resampling.LANCZOS)
im.save(dst,'WEBP',quality=86,method=6,exact=True)
j=Image.open(dst).convert('RGBA')
assert j.getchannel('A').getextrema()==(0,255)
assert not [p for p in [j.getpixel((0,0)),j.getpixel((0,j.height-1)),j.getpixel((j.width-1,0)),j.getpixel((j.width-1,j.height-1))] if p[3]>0]
print(j.size,j.mode)
