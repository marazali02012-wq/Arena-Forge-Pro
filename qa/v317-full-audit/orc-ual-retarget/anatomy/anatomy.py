from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib,json,sys
source=Path(sys.argv[1]);out=Path(sys.argv[2]);result={}
font=ImageFont.truetype('DejaVuSans.ttf',14)
for key,title in [('orc','Ork'),('guard-visible','Bronz Muhafız')]:
    d=source/f'{key}-attack'; path,=d.glob('*.webp')
    a=Image.open(path).convert('RGBA');m=json.loads((d/'qa/atlas.json').read_text())
    w,h,c=(m[k] for k in ('w','h','cols'));foot=m['foot'];n=sum(n for i,n in m['clips'].values())
    assert a.width==w*c and a.height==h*((n+c-1)//c)
    rows=[]
    sheet=Image.new('RGB',(8*166,5*177),'#253142');draw=ImageDraw.Draw(sheet)
    j=0
    for name,(first,count) in m['clips'].items():
        for i in range(first,first+count):
            tx=i%c*w;ty=i//c*h
            f=a.crop((tx,ty,tx+w,ty+h)); pix=f.getchannel('A');solid=pix.point(lambda x:255 if x>=128 else 0)
            b=solid.getbbox(); assert b
            soft=pix.getbbox()
            rows.append(dict(index=i,clip=name,opaque_box=b,any_alpha_box=soft,margins=[b[0],b[1],w-b[2],h-b[3]],bottom_minus_foot=b[3]-1-foot))
            x=(j%8)*166+(166-w)//2;y=(j//8)*177+17
            draw.line((x,y+foot,x+w,y+foot),fill='#6f6b46')
            sheet.paste(f,(x,y),pix);draw.text(((j%8)*166+8,y-16),f'{name} {i-first+1}/{count}',font=font,fill='#fff',stroke_width=0)
            j+=1
    sheet=sheet.crop((0,0,sheet.width,((j+7)//8)*177))
    sheet.save(out/f'{key}.webp',quality=91)
    result[key]=dict(title=title,atlas_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),atlas_size=a.size,foot=foot,rows=rows,frames=j,empty=0,boundaries=[r['index'] for r in rows if not min(r['margins'])],feet={clip:[r['bottom_minus_foot'] for r in rows if r['clip']==clip] for clip in m['clips']})
(out/'geometry.json').write_text(json.dumps(result,indent=2)+'\n')
print([(k,x['frames'],x['boundaries'],x['feet']) for k,x in result.items()])
