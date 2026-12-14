"""Exact R4 isolated A08-A12 padding trim. Preserve active frames and gameplay."""
import base64, hashlib, io, json, re, sys
from pathlib import Path
from PIL import Image, ImageDraw
BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
SPECS=[('A08','afA08Atlas','afA08Image',352,176,310),('A09','afA09Atlas','afA09Image',352,176,310),('A10','afA10SpriteAtlas','afA10SpriteImage',352,176,310),('A11','afA11Atlas','afA11Image',400,235,350),('A12','afA12Atlas','afA12Image',384,190,340)]
def sha(b):return hashlib.sha256(b).hexdigest()
def patch(raw,preview=None):
    if sha(raw)!=BASE:raise ValueError('wrong R4')
    out=raw;edits=[];reports={}
    board=Image.new('RGB',(1000,680),'#222a33');d=ImageDraw.Draw(board)
    for j,(label,key,img,c,ax,ay) in enumerate(SPECS):
        m=list(re.finditer(rb'const '+key.encode()+rb'="(data:image/png;base64,[^"]+)"',raw));assert len(m)==1
        uri=m[0][1];im=Image.open(io.BytesIO(base64.b64decode(uri.split(b',',1)[1],validate=True))).convert('RGBA');assert im.size==(4*c,5*c)
        fs=[im.crop((i%4*c,i//4*c,i%4*c+c,i//4*c+c)) for i in range(20)]
        boxes=[f.getchannel('A').getbbox() for f in fs];assert all(boxes)
        x=min(b[0] for b in boxes)-4;y=min(b[1] for b in boxes)-4;X=max(b[2] for b in boxes)+4;Y=max(b[3] for b in boxes)+4
        assert 0<=x<X<=c and 0<=y<Y<=c
        w,h=X-x,Y-y;packed=Image.new('RGBA',(4*w,5*h))
        for i,f in enumerate(fs):packed.paste(f.crop((x,y,X,Y)),(i%4*w,i//4*h))
        bio=io.BytesIO();packed.save(bio,format='PNG',optimize=True);blob=bio.getvalue();check=Image.open(io.BytesIO(blob)).convert('RGBA');assert check.tobytes()==packed.tobytes()
        for i,f in enumerate(fs):
            restored=Image.new('RGBA',(c,c));restored.paste(check.crop((i%4*w,i//4*h,i%4*w+w,i//4*h+h)),(x,y));assert restored.getchannel('A').tobytes()==f.getchannel('A').tobytes();assert all(a==b for a,b in zip(restored.getdata(),f.getdata()) if b[3])
            if i in (0,5,10,14):
                k=(0,5,10,14).index(i); yy=j*136;xx=112+k*220
                for n,frame in enumerate((f,restored)):
                    thumb=frame.copy();thumb.thumbnail((104,108),Image.Resampling.LANCZOS);board.paste(thumb,(xx+n*105,yy+20),thumb)
                d.text((xx,yy+3),f'{i}: R4 / trim',fill='white')
        d.text((8,j*136+48),label,fill='white');d.text((8,j*136+66),f'{w}x{h}',fill='white')
        newuri=b'data:image/png;base64,'+base64.b64encode(blob)
        old=m[0][0];new=b'const '+key.encode()+b'="'+newuri+b'"'
        draw=f'ctx.drawImage({img},frame%4*{c},Math.floor(frame/4)*{c},{c},{c},-{ax}*scale,-{ay}*scale,{c}*scale,{c}*scale);'.encode()
        newdraw=f'ctx.drawImage({img},frame%4*{w},Math.floor(frame/4)*{h},{w},{h},({x}-{ax})*scale,({y}-{ay})*scale,{w}*scale,{h}*scale);'.encode()
        for a,b in [(old,new),(draw,newdraw)]:assert out.count(a)==1;out=out.replace(a,b);edits.append((a,b))
        reports[label]={'frames':20,'before':im.size,'after':check.size,'crop':[x,y,w,h],'rgba_before':im.width*im.height*4,'rgba_after':check.width*check.height*4,'uri_before':len(uri),'uri_after':len(newuri),'draw_before':draw.decode(),'draw_after':newdraw.decode()}
    rev=out
    for a,b in reversed(edits):assert rev.count(b)==1;rev=rev.replace(b,a)
    assert rev==raw
    if preview:board.save(preview)
    return out,{'items':reports,'frames':100,'rgba_before':sum(x['rgba_before'] for x in reports.values()),'rgba_after':sum(x['rgba_after'] for x in reports.values()),'html_saved':len(raw)-len(out),'sha':sha(out),'scope':'visible RGBA + alpha equivalence; native render and FPS not tested'}
if __name__=='__main__':
    out,report=patch(Path(sys.argv[1]).read_bytes(),sys.argv[3] if len(sys.argv)>3 else None)
    with open(sys.argv[2],'xb') as f:f.write(out)
    print(json.dumps(report,indent=2))
