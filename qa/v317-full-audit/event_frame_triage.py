#!/usr/bin/env python3
"""Prioritize actual battle frames using recorded engine events and image change.
All frames remain in the input; no automatic visual acceptance or game edits.
"""
import argparse, hashlib, io, json, time, zipfile
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np

def choose(trace,changes):
    selected={}
    def mark(i,reason,radius=1):
        for j in range(max(0,i-radius),min(len(trace),i+radius+1)):
            selected.setdefault(j,set()).add(reason)
    mark(0,'start',0);mark(len(trace)-1,'end',0)
    for i,(a,b) in enumerate(zip(trace,trace[1:]),1):
        if [(x['hp'],x['live']) for x in a['actors']]!=[(x['hp'],x['live']) for x in b['actors']]:mark(i,'HP/life')
        for key in ('hits','hpWrites','dotAdds','damageCalls'):
            if len(a.get(key,[]))!=len(b.get(key,[])):mark(i,key)
    # Mirror metric only for the explicit 4-actor symmetric M01 fixture.
    if all(len(t['actors'])==4 and [a['team'] for a in t['actors']]==['ally','ally','enemy','enemy'] for t in trace):
        errors=[max(abs(t['actors'][i]['x']+t['actors'][i+2]['x']-1) for i in range(2)) for t in trace]
        first=next((i for i,v in enumerate(errors) if v>1e-8),None)
        if first is not None:mark(first,'first mirror-X difference');mark(max(range(len(errors)),key=errors.__getitem__),'max mirror-X difference')
    for i in sorted(range(1,len(changes)),key=lambda i:changes[i],reverse=True)[:3]:
        if changes[i]>0:mark(i,'large pixel change')
    return {str(i):sorted(v) for i,v in sorted(selected.items())}

def audit(archive,out):
    t=time.perf_counter();out.mkdir(parents=True,exist_ok=False);result=[]
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None;report=json.loads(z.read('result.json'));names=z.namelist();assert len(set(names))==len(names)
        total=0
        for case in report['cases']:
            label=case['label'];assert '/' not in label and '..' not in label;trace=case['trace'];assert trace and not case['errors']
            changes=[];previous=None;files=[]
            for i,row in enumerate(trace):
                assert row['errors']==0
                options=[f'{label}/{i:04d}.{ext}' for ext in ('png','jpg') if f'{label}/{i:04d}.{ext}' in names];assert len(options)==1;files.append(options[0])
                im=Image.open(io.BytesIO(z.read(options[0]))).convert('RGB');assert im.size==(int(label.split('-')[0]),360)
                pixels=np.asarray(im.resize((200,90),Image.Resampling.BOX),dtype=np.int16)
                changes.append(float(np.abs(pixels-previous).mean()) if previous is not None else 0);previous=pixels
            selected=choose(trace,changes);total+=len(trace)
            sheet=Image.new('RGB',(960,((len(selected)+2)//3)*170),(25,29,36));d=ImageDraw.Draw(sheet)
            for j,(i,reasons) in enumerate(selected.items()):
                im=Image.open(io.BytesIO(z.read(files[int(i)]))).convert('RGB');im.thumbnail((316,143),Image.Resampling.LANCZOS);x=j%3*320;y=j//3*170;sheet.paste(im,(x,y));d.text((x+3,y+143),f'#{i} '+','.join(reasons)[:49],fill='white')
            sheet.save(out/(label+'.jpg'),quality=90)
            result.append({'case':label,'scanned_frames':len(trace),'priority_frames':len(selected),'reasons':selected,'pixel_changes':changes})
        assert total==sum(n.endswith(('.png','.jpg')) for n in names)
    r={'source_sha256':report['sha'],'archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'scanned_frames':total,'priority_frames':sum(x['priority_frames'] for x in result),'cases':result,'seconds':round(time.perf_counter()-t,3),'scope':'all archived frames decoded; small resized pixel changes and engine events prioritize review only; no detection of all visual defects; no release acceptance'}
    (out/'report.json').write_text(json.dumps(r,indent=2));print(json.dumps({k:v for k,v in r.items() if k!='cases'}))

def self_test():
    trace=[{'actors':[{'hp':10,'live':True}],'hits':[]} for _ in range(12)]
    trace[5:] = [{'actors':[{'hp':8,'live':True}],'hits':[1]} for _ in range(7)]
    r=choose(trace,[0]*12);assert all(str(x) in r for x in (0,4,5,6,11));assert 'HP/life' in r['5'];assert 'hits' in r['5'];assert len(r)==5
    r=choose(trace,[0,0,0,0,0,0,0,0,0,10,0,0]);assert all(str(x) in r for x in (8,9,10));print('event and image peak controls PASS')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive',type=Path,nargs='?');p.add_argument('output',type=Path,nargs='?');p.add_argument('--self-test',action='store_true');a=p.parse_args()
    if a.self_test:self_test()
    else:assert a.archive and a.output;audit(a.archive,a.output)
