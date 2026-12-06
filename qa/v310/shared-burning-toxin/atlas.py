from pathlib import Path
from PIL import Image
root=Path(__file__).parent
size=(48,60)
sheet=Image.new('RGBA',(size[0]*10,size[1]))
for i in range(10):
 im=Image.open(root/'render'/f'{i:02}.png').convert('RGBA')
 assert im.getchannel('A').getbbox()
 sheet.paste(im.resize(size,Image.Resampling.LANCZOS),(i*size[0],0))
sheet.save(root/'cinder.webp',quality=88,method=6,exact=True)
