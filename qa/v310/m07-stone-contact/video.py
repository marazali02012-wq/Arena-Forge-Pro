"""Real Chromium replay PNGs from test.cjs; slower presentation (not game speed)."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,sys
old,new,out=map(Path,sys.argv[1:])
def ft(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def make(side,k):
    a=Image.new('RGB',(968,360),'#101923');d=ImageDraw.Draw(a)
    d.text((16,11),'M7 Toprak Yarıcı · Taş Darbesi',font=ft(31),fill='#f5f6fa')
    d.text((16,58),'ÖNCE · ORTAK VURUŞ İZİ',font=ft(20),fill='#d5e2ee')
    d.text((500,58),'SONRA · PARÇALANAN TAŞ İZİ',font=ft(20),fill='#f4d6a3')
    for x,p in [(16,old),(500,new)]:
        shot=Image.open(p/f'{side}-{k}.png').convert('RGB').crop((56,15,230,106))
        a.paste(shot.resize((452,236),Image.Resampling.LANCZOS),(x,89))
    d.text((16,335),('Mavi' if side=='ally' else 'Kırmızı')+' takım · gerçek oyun karesi · yavaş gösterim',font=ft(17),fill='#bacbd8')
    return a
make('ally',10).resize((840,312),Image.Resampling.LANCZOS).save(out.with_suffix('.webp'),quality=82,method=6)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','968x360','-r','12','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
    for side in ('ally','enemy'):
        for i in range(4,19):
            b=make(side,i).tobytes()
            for j in range(3 if 8<=i<=13 else 1):p.stdin.write(b)
    p.stdin.close()
    assert p.wait()==0
