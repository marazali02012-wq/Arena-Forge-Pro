#!/usr/bin/env python3
"""Read-only Phase28 asset triage. Flags are review leads, not visual approval."""
import argparse, base64, hashlib, io, json, time, statistics
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
CAND='d413d237e402b7567c3390716b25d78325555582e3688f238a2665d23ffa4447'
def sha(b):return hashlib.sha256(b).hexdigest()
def inspect_frame(im, box=None, divisor=1, previous=None):
    a=np.asarray(im.getchannel('A')); mask=a>32
    y,x=np.nonzero(mask); bb=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)] if len(x) else None
    flags=[]; delta=None; iou=None
    if bb is None: flags.append('EMPTY')
    elif bb[0]==0 or bb[1]==0 or bb[2]==im.width or bb[3]==im.height: flags.append('EDGE_CONTACT')
    if bb and box is not None:
        delta=max(abs(v/divisor-w) for v,w in zip(bb,box))
        if delta>2:flags.append('METADATA_DELTA_GT2')
    if previous is not None:
        union=np.count_nonzero(mask|previous)
        iou=float(np.count_nonzero(mask&previous)/union) if union else 1.
        if iou<.35:flags.append('POSE_JUMP_REVIEW')
    return {'bbox':bb,'alpha_pixels':int(mask.sum()),'metadata_delta':delta,'previous_iou':iou,'flags':flags},mask

def scan(path,out):
    t=time.perf_counter();raw=path.read_bytes();digest=sha(raw);assert digest in (BASE,CAND),'unknown source';s=raw.decode()
    def obj(k):return json.JSONDecoder().raw_decode(s[s.index(k)+len(k):])[0]
    roster=set(obj('const AF59_SELECTED_IDS=Object.freeze('));geo=obj('const geometry=');embedded=obj('const embedded=');bulk=obj('const afBulkAtlases=');bounds=obj('const afV318AtlasBounds=');a02=obj('const afA02Atlas = ')
    out.mkdir(parents=True,exist_ok=False); thumbs=[];groups=[];assets=set();covered=set()
    def decode(uri):return Image.open(io.BytesIO(base64.b64decode(uri.split(',')[1],validate=True))).convert('RGBA')
    def group(name,kind,state,im,cell,cols,indices,boxes=None,divisor=1):
        assert im.width==cell*cols and im.height%cell==0;assert len(set(indices))==len(indices)
        assert name in roster;covered.add(name);records=[];prev=None
        for j,i in enumerate(indices):
            assert 0<=i<cols*(im.height//cell);x=i%cols*cell;y=i//cols*cell
            frame=im.crop((x,y,x+cell,y+cell));r,prev=inspect_frame(frame,boxes[j] if boxes is not None else None,divisor,prev)
            r.update(frame=j,atlas_frame=i);records.append(r)
            if r['flags']:
                thumb=frame.copy();thumb.thumbnail((116,116),Image.Resampling.LANCZOS);thumbs.append((name,kind,state,j,r['flags'],thumb))
        groups.append({'id':name,'route':kind,'state':state,'frames':records})
    for key,uri in sorted(embedded.items()):
        name,state=key.split('/');m=geo[name];im=decode(uri);assets.add('embedded:'+key)
        cols=m['cols'];cell=m['cell'];count=len(m[state]);boxes=None;div=1
        # A01 source route has 32 actual paw frames and 3x-resolution non-death images.
        if name=='afn_gece_yirticisi' and state=='walk':
            assert im.size==(1920,960);cell=240;cols=8;count=32
        elif name=='afn_gece_yirticisi' and state!='death':
            assert im.size==(960,480);cell=240;div=3
        # Embedded metadata is [top,foot,front,muzzleY], NOT an xyxy bbox; avoid invalid comparison.
        group(name,'embedded',state,im,cell,cols,list(range(count)),boxes,div)
    for name,d in sorted(bulk.items()):
        im=decode(d['src']);assert sha(base64.b64decode(d['src'].split(',')[1]))==d['sha256'];assets.add('bulk:'+name)
        boxes=bounds[name]['bounds'];group(name,'bulk','all_recorded',im,d['cell'],8,list(range(len(boxes))),boxes)
    im=decode(a02['src']);assets.add('a02');name='afn_kok_titani'
    assert "if (type === 'afn_kok_titani' && !u._afBattleGhost) {\n     const titan = afA02Draw(" in s
    for state,(offset,boxes) in a02['states'].items():
        xyxy=[[x,y,x+w,y+h] for x,y,w,h in boxes]
        group(name,'A02',state,im,a02['cell'],8,list(range(offset,offset+len(boxes))),xyxy)
    counts={k:sum(k in r['flags'] for g in groups for r in g['frames']) for k in ('EMPTY','EDGE_CONTACT','METADATA_DELTA_GT2','POSE_JUMP_REVIEW')}
    from collections import Counter
    ranked=Counter(n for n,_,_,_,_,_ in thumbs)
    # Preserve ALL flags in a manifest; review sheets are not a substitute for the full sequence.
    for page in range(0,len(thumbs),60):
        subset=thumbs[page:page+60];sheet=Image.new('RGB',(960,((len(subset)+5)//6)*156),(29,34,42));d=ImageDraw.Draw(sheet)
        for i,(n,k,st,j,f,im) in enumerate(subset):
            x=i%6*160;y=i//6*156;sheet.paste(im,(x+(160-im.width)//2,y),im);d.text((x+3,y+117),n.replace('afn_','').replace('af37_','')[:25],fill='white');d.text((x+3,y+130),f'{k} {st} #{j}',fill='white');d.text((x+3,y+143),','.join(v.split('_')[0] for v in f),fill='#ffca70')
        sheet.save(out/f'flags_{page//60+1:03}.jpg',quality=91)
    report={'source_sha256':digest,'roster_size':len(roster),'covered_ids':sorted(covered),'uncovered_ids':sorted(roster-covered),'asset_count':len(assets),'groups':len(groups),'frames':sum(len(g['frames']) for g in groups),'flagged_frames':len(thumbs),'flag_counts':counts,'review_priority':ranked.most_common(),'elapsed_seconds':round(time.perf_counter()-t,3),'records':groups,'scope':'decoded atlas frames only; no raster battle, no motion/foot contact approval; flag thresholds are triage, edge may be intentional; bulk states combined may flag clip transitions','visual_gate':'NOT_APPROVED'}
    (out/'report.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps({k:v for k,v in report.items() if k!='records'},ensure_ascii=False))

def self_test():
    im=Image.new('RGBA',(32,32));r,_=inspect_frame(im);assert r['flags']==['EMPTY'];d=ImageDraw.Draw(im);d.rectangle((0,4,10,20),fill=(255,0,0,255));r,m=inspect_frame(im);assert 'EDGE_CONTACT' in r['flags'];r,_=inspect_frame(im,[10,4,12,21]);assert 'METADATA_DELTA_GT2' in r['flags'];im2=Image.new('RGBA',(32,32));ImageDraw.Draw(im2).rectangle((20,4,30,20),fill=(0,255,0,255));r,_=inspect_frame(im2,previous=m);assert 'POSE_JUMP_REVIEW' in r['flags'];r,_=inspect_frame(im2,[20,4,31,21]);assert not r['flags'];print('5/5 synthetic controls PASS')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('html',type=Path,nargs='?');p.add_argument('output',type=Path,nargs='?');p.add_argument('--self-test',action='store_true');a=p.parse_args()
    if a.self_test:self_test()
    else:assert a.html and a.output;scan(a.html,a.output)

