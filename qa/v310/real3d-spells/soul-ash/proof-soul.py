from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
font_root=Path('/usr/share/fonts/truetype/dejavu')
bold=ImageFont.truetype(str(font_root/'DejaVuSans-Bold.ttf'),21)
tiny=ImageFont.truetype(str(font_root/'DejaVuSans.ttf'),15)
def frames(where,label):return {int(x.stem.rsplit('-',1)[1]):x for x in Path(where).glob(label+'-*.png')}
def field(pic):
 with Image.open(pic) as i:return i.convert('RGB').resize((740,360),Image.Resampling.LANCZOS)
def view(c,d,t,mode):
 out=Image.new('RGB',(740,788),'#18151e');p=ImageDraw.Draw(out)
 p.text((14,8),'CAN KÜLLEŞMESİ  ·  '+mode,fill='#f6e2df',font=bold)
 p.text((636,11),f'{.04*(t+1):.2f} sn',fill='#f8b572',font=tiny)
 p.text((14,38),'ÖNCE',fill='#f7d9e2',font=tiny)
 p.text((14,420),'SONRA  ·  3B RUH KABUĞU',fill='#f8b572',font=tiny)
 out.paste(field(c),(0,58));out.paste(field(d),(0,440));return out
tasks=[('NORMAL · TEK HEDEF','ally-1-1-740-preview','fin-old','v3-new',(420,128)),('DÜŞÜK · TÜM KORİDOR','enemy-2-7-800-preview','fin-old-low','v3-new-low',(377,173))]
for i,(mode,key,ab,bb,(cx,cy)) in enumerate(tasks):
 a,b=frames(ab,key),frames(bb,key);assert sorted(a)==sorted(b)==list(range(0,141,2)),(key,len(a),len(b))
 out=Path(f'proof-{i}');out.mkdir(exist_ok=True)
 for j,t in enumerate(sorted(a)):view(a[t],b[t],t,mode).save(out/f'{j:03}.png')
 cw,ch=360,166;st=Image.new('RGB',(cw*4,2*(ch+23)),'#18151e');d=ImageDraw.Draw(st)
 for col,t in enumerate((16,30,58,116)):
  for row,source in enumerate((a,b)):
   p=field(source[t]);box=(cx-231,cy-95,cx+231,cy+118) if i==1 else (cx-162,cy-65,cx+162,cy+84);p=p.crop(box).resize((cw,ch),Image.Resampling.LANCZOS)
   y=row*(ch+23);d.text((cw*col+10,y+3),f'{["ÖNCE","SONRA"][row]}  ·  {(.04*(t+1)):.2f} sn',fill='#f7d9e2',font=tiny);st.paste(p,(col*cw,y+23))
 st.save(['NORMAL.webp','LOW.webp'][i],quality=85)
 subprocess.run(['ffmpeg','-v','error','-y','-framerate','25/2','-i',str(out/'%03d.png'),'-vf','fps=25,format=yuv420p','-c:v','libx264','-crf','23','-threads','2',str(out/'part.mp4')],check=True)
Path('movie-list.txt').write_text("file 'proof-0/part.mp4'\nfile 'proof-1/part.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','movie-list.txt','-c','copy','-movflags','+faststart','Can-Kullesmesi-once-sonra.mp4'],check=True)
