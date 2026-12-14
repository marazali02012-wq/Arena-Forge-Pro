"""V328 isolated A05 six-sheet trim. No visible pixel, animation timing or anchor changes."""
import base64, hashlib, io, json, sys
from pathlib import Path
from PIL import Image, ImageChops

BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
MARK=b'const afA05Sheets = '
DRAW=b'ctx.drawImage(im,frame%sh.cols*c,Math.floor(frame/sh.cols)*c,c,c,-c*scale/2,-ground*scale,c*scale,c*scale);'
NEW=b'if(sh.trim){const [tx,ty,tw,th]=sh.trim;ctx.drawImage(im,frame%sh.cols*tw,Math.floor(frame/sh.cols)*th,tw,th,(-c/2+tx)*scale,(-ground+ty)*scale,tw*scale,th*scale);}else '+DRAW
COUNTS={'idle':12,'walk':24,'hurt':8,'normal':17,'special':31,'transition':72}
PREFIX='data:image/png;base64,'
def sha(b): return hashlib.sha256(b).hexdigest()

def trim(sh):
    c,cols,n=sh['cell'],sh['cols'],sh['count']; rows=(n+cols-1)//cols
    assert c==278 and len(sh['durations'])==len(sh['boxes'])==n and 'trim' not in sh
    assert sh['src'].startswith(PREFIX)
    im=Image.open(io.BytesIO(base64.b64decode(sh['src'][len(PREFIX):],validate=True))).convert('RGBA')
    assert im.size==(cols*c,rows*c)
    frames=[im.crop((i%cols*c,i//cols*c,i%cols*c+c,i//cols*c+c)) for i in range(rows*cols)]
    boxes=[f.getchannel('A').getbbox() for f in frames]
    assert all(boxes[:n]) and not any(boxes[n:])
    assert [list(b) for b in boxes[:n]]==sh['boxes']
    x=min(b[0] for b in boxes[:n])-4; y=min(b[1] for b in boxes[:n])-4
    X=max(b[2] for b in boxes[:n])+4; Y=max(b[3] for b in boxes[:n])+4
    assert 0<=x<X<=c and 0<=y<Y<=c
    w,h=X-x,Y-y; packed=Image.new('RGBA',(cols*w,rows*h))
    for i,f in enumerate(frames): packed.paste(f.crop((x,y,X,Y)),(i%cols*w,i//cols*h))
    buf=io.BytesIO();packed.save(buf,format='PNG',optimize=True)
    png=buf.getvalue();new=Image.open(io.BytesIO(png)).convert('RGBA');assert new.tobytes()==packed.tobytes()
    for i,f in enumerate(frames):
        crop=new.crop((i%cols*w,i//cols*h,i%cols*w+w,i//cols*h+h)); restored=Image.new('RGBA',(c,c));restored.paste(crop,(x,y))
        assert restored.getchannel('A').tobytes()==f.getchannel('A').tobytes()
        for a,b in zip(restored.getdata(),f.getdata()):
            if b[3]: assert a==b
    src=PREFIX+base64.b64encode(png).decode();return [x,y,w,h],src,{'frames':n,'unused_cells':rows*cols-n,'before':im.size,'after':new.size,'rgba_before':im.width*im.height*4,'rgba_after':new.width*new.height*4,'uri_before':len(sh['src']),'uri_after':len(src)}

def patch(raw):
    if sha(raw)!=BASE: raise ValueError('wrong exact R4')
    assert raw.count(MARK)==raw.count(DRAW)==1
    a=raw.index(MARK)+len(MARK);b=raw.index(b';\n',a); old=raw[a:b];sheets=json.loads(old)
    assert {k:v['count'] for k,v in sheets.items()}==COUNTS
    changed=old; edits=[]; reports={}
    for k,sh in sheets.items():
        box,src,report=trim(sh)
        orig=b'"'+k.encode()+b'":{"src":"'+sh['src'].encode()+b'"'
        new=b'"'+k.encode()+b'":{"trim":'+json.dumps(box,separators=(',',':')).encode()+b',"src":"'+src.encode()+b'"'
        assert changed.count(orig)==1;changed=changed.replace(orig,new);edits.append((orig,new));reports[k]=report
    parsed=json.loads(changed)
    assert all({i:v for i,v in sh.items() if i not in ('trim','src')}=={i:v for i,v in sheets[k].items() if i!='src'} for k,sh in parsed.items())
    out=(raw[:a]+changed+raw[b:]).replace(DRAW,NEW); assert out.count(NEW)==1
    reverse=out.replace(NEW,DRAW)
    for orig,new in reversed(edits): assert reverse.count(new)==1;reverse=reverse.replace(new,orig)
    assert reverse==raw
    return out,{'sheets':reports,'frames':sum(COUNTS.values()),'rgba_before':sum(v['rgba_before'] for v in reports.values()),'rgba_after':sum(v['rgba_after'] for v in reports.values()),'html_bytes_saved':len(raw)-len(out),'candidate_sha256':sha(out),'scope':'exact pixel/alpha and metadata equivalence; native sampling and FPS not measured'}

if __name__=='__main__':
    out,report=patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2],'xb') as f:f.write(out)
    print(json.dumps(report,indent=2))
