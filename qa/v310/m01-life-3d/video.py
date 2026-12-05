from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys,subprocess
ROOT=Path(__file__).resolve().parent
def txt(d,xy,t,size,color):
    d.text(xy,t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',size),fill=color)
def panel(i,who,event):
    x=Image.new('RGB',(960,410),'#111b28'); d=ImageDraw.Draw(x)
    txt(d,(16,13),'M1 · Sahaya giriş ve düşüş',32,'#eef6ff')
    txt(d,(16,64),'ÖNCE',22,'#bfcede')
    txt(d,(492,64),'SONRA · HACİMLİ ZEMİN EFEKTİ',22,'#87d8ef')
    for v,p in [('old',16),('new',492)]:
        f=Image.open(ROOT/v/who/f'f{i:03}.png').convert('RGB')
        k=f.resize((452,209),Image.Resampling.LANCZOS)
        x.paste(k,(p,100))
    txt(d,(16,332),event,25,'#e9f4fc')
    txt(d,(16,372),'Gerçek oyun motoru · orijinal karakter ve düşme hareketi korunuyor',17,'#a2bdd0')
    return x
names=[('740-ally-1-af37_kilicli_asker','Mavi takım'),('800-enemy-1-af37_kilicli_asker','Kırmızı takım')]
panel(3,names[0][0],'Mavi takım · sahaya giriş').save(ROOT/'proof.webp',quality=78,method=6)
out=ROOT/'M1_Sahaya_Giris_ve_Dusus_Onizleme.mp4'
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x410','-r','10','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
    for name,team in names:
        for f in range(31):
            art=panel(f,name,team+(' · sahaya giriş' if f<12 else ' · düşüş')).tobytes()
            for j in range(3 if f in (2,13,25) else 1):p.stdin.write(art)
    p.stdin.close()
    assert p.wait()==0
