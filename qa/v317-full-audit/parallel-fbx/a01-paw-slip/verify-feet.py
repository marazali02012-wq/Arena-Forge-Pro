"""Report specific painted foreground paw over an unchanged A01 walk cell, no writes to source."""
import hashlib,itertools,json,sys
from pathlib import Path
from PIL import Image,ImageDraw
trace,atlas,out=map(Path,sys.argv[1:4]); out.mkdir(exist_ok=True)
data=json.loads(trace.read_text())
assert data['sha']=='d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7'
assert data['tickMs']==16
sha=hashlib.sha256(atlas.read_bytes()).hexdigest()
assert sha=='4aa58e72ea2a03c6725db6e47023f8f800c9ba53539aeed4419a932660ac0eab'
a=Image.open(atlas).convert('RGBA');assert a.size==(960,480)
# Closest front paw in the fixed left-facing frame 1, visually identified on source.
# Pixel 49,181 lies on its opaque underside; no lower opaque silhouette in this cell.
cell=a.crop((240,0,480,240)).getchannel('A')
qX,qY=49,181
assert cell.getpixel((qX,qY))>=160 and 181==max(y for y in range(240) if cell.crop((0,y,240,y+1)).getextrema()[1]>=160)
proof=[]
rows=[]
for run in data['runs']:
    if run['scenario']!='walk': continue
    fs=[]
    for i,step in enumerate(run['steps']):
        fs += [(i, f) for f in step['frames'] if f['state']=='walk' and f['nativeW']==960]
    groups=[list(g) for _,g in itertools.groupby(fs,key=lambda p:p[1]['frame'])]
    samples=next(g for g in groups if g[0][1]['frame']==1 and len(g)>=9)
    assert len(samples)==10
    (start,first),(end,last)=samples[0],samples[-1]
    assert (start,end)==(9,18)
    def project(f):
        return [f['x']-f['facing']*(qX/3-40)*f['scale'], f['y']-f['hover']*f['px']+(qY/3-f['feet'])*f['scale']]
    assert all(f['hover']==0 and f['groundY']==f['y'] and f['feet']==61 for _,f in samples)
    p0,p1=project(first),project(last)
    assert all(1.05<f['groundY']-project(f)[1]<1.16 for _,f in samples)
    dx=p1[0]-p0[0]
    exp=8.95 if run['width']==740 else 9.68
    assert abs(abs(dx)-exp)<.02, (run['key'],dx)
    assert dx*first['facing']>0
    rows.append(dict(case=run['key'],frame=1,ticks=[start,end],interval_ms=(end-start)*16,css_paw_dx=round(dx,4),css_above_lane=round(first['groundY']-p0[1],4)))
    if run['lane']==1:
        for step,v in [(start,p0),(end,p1)]:
            img=Image.open(trace.parent/f"{run['key']}-t{step:03d}.webp").convert('RGB')
            origX,origY=int(run['width']*.29),17+run['lane']*47
            assert img.size==(int(run['width']*.46),162)
            x,y=round(v[0]-origX),round(v[1]-origY)
            cx,cy=round(p0[0]-origX),round(p0[1]-origY)
            crop=img.crop((cx-70,cy-74,cx+70,cy+24))
            jx,jy=x-cx+70,y-cy+74
            d=ImageDraw.Draw(crop); d.ellipse((jx-3,jy-3,jx+3,jy+3),outline='#ffda72',width=1);d.text((2,1),f"{run['width']} {run['team']} t{step:02}",fill='white',stroke_width=1,stroke_fill='black')
            proof.append(crop)
assert len(rows)==12 and len(proof)==8
sheet=Image.new('RGB',(280,392))
for i,img in enumerate(proof): sheet.paste(img,(i%2*140,i//2*98))
sheet.resize((560,784)).save(out/'PAW-TRACE.webp',quality=93)
(out/'PAW-RESULT.json').write_text(json.dumps({'candidate_sha256':data['sha'],'walk_asset_sha256':sha,'atlas_frame':1,'source_xy':(qX,qY),'cases':rows},indent=2)+'\n')
print(len(rows),'cases, same cell; measured CSS displacements',sorted({r['css_paw_dx'] for r in rows}))
