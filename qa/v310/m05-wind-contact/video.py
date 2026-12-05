"""Real Chromium replay PNGs from test.cjs; slower presentation (not game speed)."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,sys
old,new,out=map(Path,sys.argv[1:])
def ft(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def make(side,k):
    a=Image.new('RGB',(968,360),'#101923');d=ImageDraw.Draw(a)
    d.text((16,11),'M5 Alize Bıçaklı · Rüzgâr Kesiği',font=ft(31),fill='#f5f6fa')
    d.text((16,58),'ÖNCE · BUZ DİKENİ',font=ft(20),fill='#d5e2ee')
    d.text((500,58),'SONRA · RÜZGÂR TEMASI',font=ft(20),fill='#f4d6a3')
    for x,p in [(16,old),(500,new)]:
        shot=Image.open(p/f'{side}-{k}.png').convert('RGB').crop((112 if side=='ally' else 128,22,344 if side=='ally' else 388,145))
        a.paste(shot.resize((452,236),Image.Resampling.LANCZOS),(x,89))
    d.text((16,335),('Mavi' if side=='ally' else 'Kırmızı')+' takım · gerçek oyun karesi · yavaş gösterim',font=ft(17),fill='#bacbd8')
    return a
make('ally',19).resize((840,312),Image.Resampling.LANCZOS).save(out.with_suffix('.webp'),quality=82,method=6)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','968x360','-r','12','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
    for side in ('ally','enemy'):
        for i in range(7,28):
            b=make(side,i).tobytes()
            for j in range(3 if 16<=i<=23 else 1):p.stdin.write(b)
    p.stdin.close()
    assert p.wait()==0
