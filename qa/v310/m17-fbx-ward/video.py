from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,subprocess,sys
root,out=Path(sys.argv[1]),Path(sys.argv[2])
W,H=800,384
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def frame(folder,key,i):return Image.open(root/folder/'motion'/key/f'{i:04}.jpg').convert('RGB')
def title(im,text):ImageDraw.Draw(im).text((13,4),text,font=font,fill='#f2ece1')
def phone(p,a,k,j,w,title0):
 i=Image.new('RGB',(W,H),'#16161c')
 i.paste(frame(a,k,j).resize((w,360),Image.Resampling.LANCZOS),((W-w)//2,24));title(i,title0);p.stdin.write(i.tobytes())
norm='740-ally-0-same'
q=next(a for a in json.loads((root/'after-normal'/'results.json').read_text()) if a['label']==norm)
impact=[i for i,x in enumerate(q['trace']) if x['normal'] and (i==0 or len(x['normal'])>len(q['trace'][i-1]['normal']))][1]
cases=[
 ('before-normal','after-normal',norm,'Mavi / Normal kılıç vuruşu',740,range(max(0,impact-12),impact+13),range(impact-5,impact+9),(322,60)),
 ('before','after','740-ally-0-same','Mavi / Kemik Duvarı',740,range(4,38),range(6,26),(322,60)),
 ('before','after','800-enemy-1-same','Kırmızı / Kemik Duvarı',800,range(4,38),range(6,26),(477,103)),
]
with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 for a,b,k,label,w,wide,close,mid in cases:
  for d,l in ((a,'Önce'),(b,'Sonra')):
   for i in wide:phone(p,d,k,i,w,f'M17  •  {label}  •  {l}  •  Normal hız')
 for a,b,k,label,w,wide,close,mid in cases:
  for i in close:
   im=Image.new('RGB',(W,H),'#16161c');title(im,f'{label}  •  Solda önce, sağda sonra  •  0,5×')
   x,y=mid
   for j,d in enumerate((a,b)):
    tile=frame(d,k,i);f=tile.width/w
    tile=tile.crop(tuple(round(v*f) for v in (x-96,max(0,y-38),x+96,y+106)))
    tile=tile.resize((375,round(375*tile.height/tile.width)),Image.Resampling.LANCZOS)
    im.paste(tile,(11+j*397,33))
   for _ in range(2):p.stdin.write(im.tobytes())
 for a,l in (('before-expiry','Önce'),('after-expiry','Sonra')):
  f=root/a/'motion'/'740-ally-0-same'
  if f.exists():
   for i in range(74,91):phone(p,a,'740-ally-0-same',i,740,f'M17  •  {l}  •  2,8 saniyelik korumanın sona ermesi')
 p.stdin.close();assert p.wait()==0
