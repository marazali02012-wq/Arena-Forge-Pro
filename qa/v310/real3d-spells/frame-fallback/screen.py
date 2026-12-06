from PIL import Image,ImageDraw,ImageChops
files=['normal-old','normal-new','qa-old','qa-new']
out=Image.new('RGB',(1480,768),'#202632')
for i,p in enumerate(files):
 im=Image.open(p+'/frame.png').convert('RGB')
 print(p,im.size)
 x=(i%2)*740;y=(i//2)*384
 out.paste(im.resize((740,360)),(x,y+24))
 ImageDraw.Draw(out).text((x+12,y+5),p,fill='white')
out.save('fired.webp',quality=85)
a,b=(Image.open(p+'/frame.png').convert('RGB') for p in files[:2])
d=ImageChops.difference(a,b)
print('Normal image delta:',d.getbbox(),sum(px!=(0,0,0) for px in d.getdata()),'pixels in',a.width*a.height)
cut=Image.new('RGB',(760,390),'#141820');draw=ImageDraw.Draw(cut)
for i,p in enumerate(files):
 im=Image.open(p+'/frame.png').convert('RGB').crop((355,0,755,180)).resize((380,171))
 x=i%2*380;y=i//2*195
 cut.paste(im,(x,y+23));draw.text((x+8,y+5),['Normal / once','Normal / sonra','Cizim kesildi / once','Cizim kesildi / sonra'][i],fill='white')
cut.save('PROOF.webp',quality=88)
