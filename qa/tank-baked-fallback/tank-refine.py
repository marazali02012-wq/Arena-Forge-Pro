import sys
from pathlib import Path
from PIL import Image,ImageFilter,ImageChops
src,dst=map(Path,sys.argv[1:])
m=Image.open(src).convert('RGBA')
# Restore local armor edge contrast lost when resampling the original mesh.
# Keep silhouette and alpha byte-identical. Blend light correction only inside art.
alpha=m.getchannel('A')
rgb=m.convert('RGB')
sharp=rgb.filter(ImageFilter.UnsharpMask(radius=.8,percent=140,threshold=4))
mask=alpha.filter(ImageFilter.MinFilter(3)).point(lambda a:min(255,a*2))
im=Image.composite(sharp,rgb,mask)
im.putalpha(alpha)
assert not ImageChops.difference(im.getchannel('A'),alpha).getbbox()
im.save(dst,lossless=True,method=6)
dst.with_suffix('.json').write_bytes(src.with_suffix('.json').read_bytes())
