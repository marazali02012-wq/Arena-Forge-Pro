import base64,io
from pathlib import Path
from PIL import Image,ImageDraw
def sheet(name,files):
    assert all(p.is_file() for p in files),str(files)
    canvas=Image.new('RGB',(740,len(files)*380),'#181818')
    draw=ImageDraw.Draw(canvas)
    for i,p in enumerate(files):
        img=Image.open(p).convert('RGB')
        assert img.size[1]==360 and img.size[0] in (740,800)
        canvas.paste(img.resize((740,360)),(0,i*380+20))
        draw.text((8,i*380+3),p.name,fill='white')
    out=io.BytesIO();canvas.save(out,'JPEG',quality=72,optimize=True)
    data=base64.b64encode(out.getvalue()).decode()
    for i in range(0,len(data),1800):print(f'AFVIS:{name}:{i//1800:04d}:{data[i:i+1800]}')
for team in ('ally','enemy'):
    b=Path('battle');d=Path('death')/f'740-{team}-1';m=Path('motion-'+team)
    files=sorted(b.glob(f'original-740-{team}-1-*.png'))
    assert len(files)>=3,files
    for i in range(0,len(files),3):sheet(f'{team}-battle-{i//3}',files[i:i+3])
    files=sorted(d.glob('death-*.png'))
    assert len(files)>=3,files
    sheet(f'{team}-death',[d/'before.png',files[0],files[len(files)//2],files[-1],d/'after.png'])
    frames=sorted(m.rglob('*.jpg'))
    assert len(frames)>50,frames
    for i,start in enumerate((0, max(0,len(frames)-75))):
        picks=[frames[min(len(frames)-1,start+j)] for j in (0,15,30,45,60)]
        sheet(f'{team}-motion-{i}',picks)
print('AFVIS_COMPLETE')
