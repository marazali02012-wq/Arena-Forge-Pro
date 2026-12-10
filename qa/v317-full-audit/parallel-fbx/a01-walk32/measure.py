"""Independent A01 Canvas engine QA; manifest anchors are not skeletal joints or optical tracks."""
from pathlib import Path
from PIL import Image,ImageDraw
import collections,hashlib,json,math,sys
run,atlas,meta,prior,out=map(Path,sys.argv[1:6]);out.mkdir(exist_ok=True)
d=json.loads((run/'trace.json').read_text()); m=json.loads(meta.read_text()); old=json.loads(prior.read_text())
assert m['cell_px']==240 and m['logical_cell']==80 and m['atlas_size']==[1920,960]
assert hashlib.sha256(atlas.read_bytes()).hexdigest()==d['atlas_sha']==m['new_walk_sha256']
assert old['sha']=='d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7'
A=Image.open(atlas).getchannel('A');assert A.size==(1920,960)
paws=list(m['frames'][0]['paws']);assert set(paws)=={'front_far','front_near','rear_near','rear_far'}
def alpha_ok(cell,x,y):
    X=cell%8*240+round(x);Y=cell//8*240+round(y)
    return A.crop((X-3,Y-3,X+4,Y+4)).getextrema()[1]>=40
for i,frame in enumerate(m['frames']):
    assert i==frame['frame']
    assert set(frame['paws'])==set(paws)
    assert frame['paws']['rear_far']['xy'] is None and frame['paws']['rear_far']['status']=='occluded'
    for p in set(paws)-{'rear_far'}:
        q=frame['paws'][p]
        assert q['status'] in ('swing','grounded') and alpha_ok(i,*q['xy']),(i,p,q)
oldRuns={r['key'].removesuffix('-walk'):r for r in old['runs'] if r['scenario']=='walk'}
results={}; proof={}; checkpoints={}
for r in d['runs']:
    key=r['key']; O=oldRuns[key]['steps']; cssW,cssH,backW,backH,*_=r['dims']
    Sx=backW/cssW;Sy=backH/cssH
    drawn=[]; parity=0
    for j,row in enumerate(r['steps']):
        assert not row['error'] and row['hp']==3000 and row['portals']==[39819,39819],(key,j)
        if j<len(O):
            assert abs(row['t']-O[j]['t'])<1e-7 and abs(row['pos']-O[j]['xs'][0])<1e-7 and row['hp']==O[j]['hp'][0] and row['portals']==O[j]['portal'],(key,j,row['pos'],O[j]['xs'][0])
            parity+=1
        if not row['draws']:
            assert j<3,(key,j,'missing actual 32 atlas draw')
            continue
        assert len(row['draws'])==len(row['layout'])==1,(key,j,row['draws'])
        f=row['draws'][0];L=row['layout'][0]
        a,b,c,four,e,g=f['m']; sx,sy,sw,sh,dx,dy,dw,dh=f['args']
        idx=int(sx/240+sy/240*8)
        assert idx in range(32) and [sw,sh]==[240,240] and L['state']=='walk' and f['sameAsset'],(key,j)
        assert math.copysign(1,a)==(-1 if r['team']=='ally' else 1),(key,j)
        points={}
        for name,p in m['frames'][idx]['paws'].items():
            if p['xy'] is None:
                points[name]=dict(status=p['status'],xy=None)
                continue
            x,y=p['xy']; X=dx+x*dw/240;Y=dy+y*dh/240
            P=((a*X+c*Y+e)/Sx,(b*X+four*Y+g)/Sy)
            points[name]=dict(status=p['status'],xy=P,above_ground=L['groundY']-P[1])
        drawn.append(dict(tick=j,cell=idx,points=points))
    assert len(drawn)>=140 and len({x['cell'] for x in drawn})>=27,(key,len(drawn),len({x['cell'] for x in drawn}))
    data={}
    for p in paws:
        a=collections.Counter(x['points'][p]['status'] for x in drawn)
        groups=[]
        for x in drawn:
            v=x['points'][p]
            if v['status']=='grounded':
                if not groups or x['tick']!=groups[-1][-1][0]+1:groups.append([])
                groups[-1].append((x['tick'],*v['xy'],v['above_ground']))
            else:continue
        ranges=[max(t[1] for t in g)-min(t[1] for t in g) for g in groups if len(g)>1]
        w=[]
        for g in groups:
            for j in range(len(g)-9):
                z=g[j:j+10];w.append(max(v[1] for v in z)-min(v[1] for v in z))
        if p=='rear_far':
            assert not groups and a['occluded']==len(drawn),(key,p)
            data[p]={'counts':dict(a),'verdict':'occluded/unverified; no contact coordinates'}
        else:
            assert a['swing'] and a['grounded'] and w and ranges,(key,p)
            swing=[x['points'][p]['above_ground'] for x in drawn if x['points'][p]['status']=='swing']
            data[p]={'counts':dict(a),'swingGroundOffsetPx':[round(min(swing),5),round(max(swing),5)],'maxGroundedRangePx':round(max(ranges),5),'max144msRangePx':round(max(w),5),
                     'windows144ms':len(w),'groundOffsetPx':[round(min(t[3] for g in groups for t in g),5),round(max(t[3] for g in groups for t in g),5)]}
    results[key]={'draws':len(drawn),'commonMechanicTicks':parity,'atlasFrames':len({x['cell'] for x in drawn}),'paws':data}
    selected={j:next((z for z in drawn if z['tick']==j),None) for j in [4,13,20,29,38,47,64,73]}
    if r['lane']==1:
        proof[key]=(r,selected)
assert len(results) in (1,12)
obj={'candidate':d['sha'],'atlas':d['atlas_sha'],'old_mechanical_trace':old['sha'],'total_mechanic_parity':sum(z['commonMechanicTicks'] for z in results.values()),'cases':results}
(out/'SUMMARY.json').write_text(json.dumps(obj,indent=2)+'\n')
if proof:
    img=Image.new('RGB',(620,138*len(proof)),'#222125')
    for c,(name,(r,sel)) in enumerate(proof.items()):
        for i,j in enumerate((38,47,64,73)):
            z=sel[j];assert z
            im=Image.open(run/f'{name}-t{j:03d}.webp').convert('RGB')
            sw,sh,*_=r['dims']; X,Y=im.width/sw,im.height/sh
            vis=[q['xy'] for q in z['points'].values() if q['xy']]
            cx=round(sum(q[0] for q in vis)/len(vis)*X);cy=round(sum(q[1] for q in vis)/len(vis)*Y)
            cut=im.crop((cx-76,cy-83,cx+76,cy+16));dr=ImageDraw.Draw(cut)
            for q in z['points'].values():
                if q['xy']:
                    x,y=q['xy'];x=round(x*X)-cx+76;y=round(y*Y)-cy+83
                    co='#64ffc6' if q['status']=='grounded' else '#ffcc75'
                    dr.ellipse((x-3,y-3,x+3,y+3),outline=co,width=1)
            pix=cut.resize((152,99),Image.Resampling.LANCZOS)
            x=i*155;y=c*138+24
            img.paste(pix,(x,y))
            ImageDraw.Draw(img).text((x+3,y-15),f'{name} {j} / {z["cell"]}',fill='white')
    img.save(out/'WALK32-ENGINE-PAWS.webp',quality=94)
print(len(results),obj['total_mechanic_parity'])
for p in set(paws)-{'rear_far'}:
    print(p,max(x['paws'][p]['max144msRangePx'] for x in results.values()),sum(x['paws'][p]['windows144ms'] for x in results.values()))
