from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,subprocess
OLD,NEW=map(Path,sys.argv[1:3])
def text(d,p,t,n,fill):
    d.text(p,t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n),fill=fill)
def frame(label,i,caption):
    a=Image.new('RGB',(960,410),'#111b28');d=ImageDraw.Draw(a)
    text(d,(16,12),'M1 Kılıçlı Asker · Normal vuruş',30,'#e9f5ff')
    text(d,(16,61),'ÖNCE · BEYAZ YAY',22,'#d1dcf0')
    text(d,(490,61),'SONRA · 3D ÇELİK KIYMIKLARI',22,'#91e2f3')
    for p,x in ((OLD,16),(NEW,490)):
        f=Image.open(p/f'{label}-{i}.png').convert('RGB')
        a.paste(f.resize((454,206),Image.Resampling.LANCZOS),(x,98))
    text(d,(16,331),caption,25,'#eaf8ff')
    text(d,(16,370),'Gerçek oyun motoru · eski ve yeni aynı isabet anında',17,'#9cbbd5')
    return a
normal='740-ally-1-normal';enemy='800-enemy-1-normal'
frame(normal,73,'Mavi takım · normal isabet').save('M1_Normal_Once_Sonra.jpg',quality=91)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size','960x410','-framerate','8','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','M1_Normal_Vurus_Onizleme.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
    for k,n in [(normal,'Mavi takım'),(enemy,'Kırmızı takım')]:
        for _ in range(2):
            for i in range(71,81):
                a=frame(k,i,n+' · normal isabet').tobytes()
                for j in range(2 if i in (72,73,74) else 1):p.stdin.write(a)
    p.stdin.close()
    assert p.wait()==0
