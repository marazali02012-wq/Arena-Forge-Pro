"""V328 isolated A05 transition trim; preserve visible pixels, timing, anchors and all 72 frames."""
import base64
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from PIL import Image

BASE = 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
MARK = b'const afA05Sheets = '
DRAW = b'ctx.drawImage(im,frame%sh.cols*c,Math.floor(frame/sh.cols)*c,c,c,-c*scale/2,-ground*scale,c*scale,c*scale);'
NEW_DRAW = b'''if(sh.trim){const [tx,ty,tw,th]=sh.trim;ctx.drawImage(im,frame%sh.cols*tw,Math.floor(frame/sh.cols)*th,tw,th,(-c/2+tx)*scale,(-ground+ty)*scale,tw*scale,th*scale);}else ctx.drawImage(im,frame%sh.cols*c,Math.floor(frame/sh.cols)*c,c,c,-c*scale/2,-ground*scale,c*scale,c*scale);'''

def sha(b):
    return hashlib.sha256(b).hexdigest()

def patch(raw):
    if sha(raw) != BASE:
        raise ValueError('wrong exact R4')
    assert raw.count(MARK)==1 and raw.count(DRAW)==1
    at=raw.index(MARK)+len(MARK)
    end=raw.index(b';\n',at)
    old_json=raw[at:end]
    sheets=json.loads(old_json)
    sh=sheets['transition']; cell=sh['cell']; cols=sh['cols']; count=sh['count']
    assert (cell,cols,count)==(278,9,72) and 'trim' not in sh
    prefix='data:image/png;base64,'
    assert sh['src'].startswith(prefix)
    orig=Image.open(io.BytesIO(base64.b64decode(sh['src'][len(prefix):],validate=True))).convert('RGBA')
    assert orig.size==(cols*cell,count//cols*cell)
    frames=[orig.crop((i%cols*cell,i//cols*cell,i%cols*cell+cell,i//cols*cell+cell)) for i in range(count)]
    boxes=[f.getchannel('A').getbbox() for f in frames];assert all(boxes)
    # Four transparent pixels on every side; refuse if the original cannot supply the gutter.
    tx=min(b[0] for b in boxes)-4;ty=min(b[1] for b in boxes)-4
    x2=max(b[2] for b in boxes)+4;y2=max(b[3] for b in boxes)+4
    assert 0<=tx<x2<=cell and 0<=ty<y2<=cell
    tw=x2-tx;th=y2-ty
    packed=Image.new('RGBA',(cols*tw,count//cols*th))
    for i,f in enumerate(frames):packed.paste(f.crop((tx,ty,x2,y2)),(i%cols*tw,i//cols*th))
    buf=io.BytesIO();packed.save(buf,format='PNG',optimize=True)
    png=buf.getvalue();decoded=Image.open(io.BytesIO(png)).convert('RGBA')
    assert decoded.tobytes()==packed.tobytes()
    for i,f in enumerate(frames):
        cropped=decoded.crop((i%cols*tw,i//cols*th,i%cols*tw+tw,i//cols*th+th))
        assert cropped.tobytes()==f.crop((tx,ty,x2,y2)).tobytes()
        restored=Image.new('RGBA',(cell,cell));restored.paste(cropped,(tx,ty))
        assert restored.getchannel('A').tobytes()==f.getchannel('A').tobytes()
        # Compare every visible RGBA pixel, including partially transparent antialiasing.
        assert all(a==b for a,b in zip(restored.getdata(),f.getdata()) if b[3])
    # Edit only transition entry, preserve every other byte of the six-sheet JSON.
    old_src=sh['src'].encode();new_src=(prefix+base64.b64encode(png).decode()).encode()
    assert old_json.count(old_src)==1
    anchor=b'"transition":{"src":"'+old_src+b'"'
    assert old_json.count(anchor)==1
    new_anchor=b'"transition":{"trim":'+json.dumps([tx,ty,tw,th],separators=(',',':')).encode()+b',"src":"'+new_src+b'"'
    new_json=old_json.replace(anchor,new_anchor)
    check=json.loads(new_json);assert all(check[k]==sheets[k] for k in sheets if k!='transition')
    assert {k:v for k,v in check['transition'].items() if k not in ('trim','src')}=={k:v for k,v in sh.items() if k!='src'}
    out=raw[:at]+new_json+raw[end:];out=out.replace(DRAW,NEW_DRAW)
    assert out.count(NEW_DRAW)==1 and out.count(new_anchor)==1
    assert out.replace(NEW_DRAW,DRAW).replace(new_anchor,anchor)==raw
    report={'frames_pixel_verified':count,'original_atlas':orig.size,'trimmed_atlas':decoded.size,'trim':[tx,ty,tw,th],
            'old_rgba_bytes':orig.width*orig.height*4,'new_rgba_bytes':decoded.width*decoded.height*4,
            'old_uri_bytes':len(old_src),'new_uri_bytes':len(new_src),'html_bytes_saved':len(raw)-len(out),
            'candidate_sha256':sha(out),'scope':'source and visible pixel equivalence; real canvas sampling/FPS not tested'}
    return out,report

if __name__=='__main__':
    out,report=patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2],'xb') as f:f.write(out)
    print(json.dumps(report,indent=2))
