from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
fonts=Path('/usr/share/fonts/truetype/dejavu')
bold=ImageFont.truetype(str(fonts/'DejaVuSans-Bold.ttf'),20);tiny=ImageFont.truetype(str(fonts/'DejaVuSans.ttf'),14)
def field(p):
 with Image.open(p) as a:return a.convert('RGB').resize((740,360),Image.Resampling.LANCZOS)
def scan(dir,key):return {int(p.stem.rsplit('-',1)[1]):p for p in Path(dir).glob(key+'-*.png')}
tasks=[('normal','ally-1-7-740-preview','NORMAL · MAVİ TAKIM',136),('low','enemy-2-7-800-preview','DÜŞÜK · KIRMIZI TAKIM',173)]
for tag,key,name,y in tasks:
 old,new=scan('base-'+tag,key),scan('final-'+tag,key)
 assert sorted(old)==sorted(new)==list(range(39)),(tag,len(old),len(new))
 folder=Path('frames-'+tag);folder.mkdir(exist_ok=True)
 for i in sorted(old):
  im=Image.new('RGB',(740,788),'#141924');d=ImageDraw.Draw(im)
  d.text((14,7),'GÖK YARIĞI  ·  '+name,fill='#f3edf2',font=bold)
  k='GİDİŞ' if i<8 else 'DÖNÜŞ' if i<23 else 'İKİNCİ GEÇİŞ SONU'
  d.text((14,36),'ÖNCE  ·  YAVAŞ ÇEKİM',fill='#e6d3d7',font=tiny)
  d.text((14,418),'SONRA  ·  3B ÇEKİÇ',fill='#9ce6fe',font=tiny)
  d.text((532,36),f'{k}  ·  {(i+1)*.04:.2f} s',fill='#a8dcee',font=tiny)
  im.paste(field(old[i]),(0,58));im.paste(field(new[i]),(0,440));im.save(folder/f'{i:03}.png')
 board=Image.new('RGB',(1440,306),'#141924');d=ImageDraw.Draw(board)
 for col,i in enumerate((1,4,14,19)):
  for row,s in enumerate([old,new]):
   img=field(s[i]);img=img.crop((0,max(0,y-76),740,y+109)).resize((360,130),Image.Resampling.LANCZOS)
   d.text((col*360+7,row*153+3),f'{["ÖNCE","SONRA"][row]}   ·   {(i+1)*.04:.2f} sn',fill='#daf2ff',font=tiny);board.paste(img,(col*360,row*153+23))
 board.save(tag.upper()+'.webp',quality=85)
 subprocess.run(['ffmpeg','-v','error','-y','-framerate','10','-i',str(folder/'%03d.png'),'-vf','fps=20,format=yuv420p','-threads','2','-c:v','libx264','-crf','22',str(folder/'part.mp4')],check=True)
Path('video-list.txt').write_text("file 'frames-normal/part.mp4'\nfile 'frames-low/part.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','video-list.txt','-c','copy','-movflags','+faststart','Gok-Yarigi-once-sonra.mp4'],check=True)
