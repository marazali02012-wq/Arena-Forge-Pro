"""Compare A12 effect routing in isolated stock/candidate runs, preserving exact mechanics."""
import json,sys,hashlib
from collections import Counter
from pathlib import Path
from PIL import Image,ImageDraw
old,new,base=map(Path,sys.argv[1:4]); make_proof=len(sys.argv)>4
A=json.loads((old/'trace.json').read_text()); B=json.loads((new/'trace.json').read_text())
src=base.read_bytes(); assert hashlib.sha256(src).hexdigest()==A['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
k=b'const M52_LOCK='; assert src.count(k)==1
i=src.index(k)+len(k)
keys,_=json.JSONDecoder().raw_decode(src[i:i+3500].decode('utf8',errors='ignore'))
assert len(keys)==91 and keys==json.loads(Path(__file__).with_name('archived-keys.json').read_text())
assert A['rows'].keys()==B['rows'].keys()
metrics=Counter(); summary={}
for key,aa in A['rows'].items():
    width,team,lane,case=key.split('-',3);lane=int(lane); bb=B['rows'][key]
    assert len(aa)==len(bb)==70
    for j,(a,b) in enumerate(zip(aa,bb)):
        assert {k:v for k,v in a.items() if k!='marks'}=={k:v for k,v in b.items() if k!='marks'}, (key,j)
    ma=[(i,m) for i,r in enumerate(aa) for m in r['marks']];mb=[(i,m) for i,r in enumerate(bb) for m in r['marks']]
    assert ma and ma[0][0]==35,(key,ma)
    a35=aa[35]
    if case in ('portal-cross','portal-ok'):
        p=0 if team=='ally' else 1
        assert aa[34]['portal'][p]==39770 and a35['portal']==[39819,39819],key
        assert a35['lanes']==[[39819]*3,[39819]*3] and a35['target'][3]==0,key
        assert ['repair',team,a35['t'],49,lane] in a35['hitCalc'],key
        assert len(ma)==len(mb) and mb[0][0]==35 and all(m['lane']==lane for _,m in mb),key
        x=.055 if team=='ally' else .945
        assert all(abs(m['x']-x)<1e-7 for _,m in mb),key
        if case=='portal-cross':
            assert a35['casterLane']!=lane and all(m['lane']==a35['casterLane'] for _,m in ma),key
            metrics['wrong_lane_frames_before']+=len(ma)
        else: assert ma==mb,key
    elif case=='ward-ok':
        assert a35['target'][2:4]==[1500,256] and aa[34]['target'][3]==0,key
        assert all(m['lane']==lane and m['x']==a35['target'][0] for _,m in mb),key
        assert ma==mb,key
    else:
        assert not mb and a35['target'][3]==0 and not a35['hitCalc'],key
        assert aa[34]['portal']==a35['portal']==[39819,39819],key
        metrics['false_success_frames_before']+=len(ma)
    summary[key]={'cast_tick':35,'old_atlas_lane':ma[0][1]['lane'],'new_atlas_lane':mb[0][1]['lane'] if mb else None,
                  'old_atlas_frames':len(ma),'new_atlas_frames':len(mb),'portals_after':a35['portal'],'ward_after':a35['target'][3]}
metrics['paired_mechanical_ticks']=sum(map(len,A['rows'].values()))
metrics['paired_cases']=len(summary)
if make_proof:
    assert len(summary)==60,metrics
    dst=Path(sys.argv[4]);dst.mkdir(exist_ok=True)
    out=Image.new('RGB',(1040,1680),'#1a181b')
    pairs=[(740,'ally',0,'portal-cross'),(800,'enemy',1,'portal-cross'),(740,'ally',0,'portal-full'),(800,'enemy',1,'portal-full'),(740,'ally',0,'ward-lost'),(800,'enemy',1,'ward-lost')]
    for row,(w,t,l,c) in enumerate(pairs):
        for col,(stem,title) in enumerate([(old,'Once'),(new,'Sonra')]):
            f=stem/f'{w}-{t}-{l}-{c}-{c}.webp'
            im=Image.open(f).convert('RGB').resize((520,253), Image.Resampling.LANCZOS)
            x=col*520;y=row*280
            out.paste(im,(x,y+24));ImageDraw.Draw(out).text((x+8,y+7),f'{title} | {w}x360 | {t} L{l+1} | {c}',fill='#fff2d2')
    out.save(dst/'A12-ETKI-KANIT.webp',quality=90)
    obj={'base':A['sha'],'candidate':B['sha'],'archive_motion_keys':len(keys),'metrics':dict(metrics),'cases':summary}
    (dst/'SUMMARY.json').write_text(json.dumps(obj,separators=(',',':'))+'\n')
print(dict(metrics))
