import hashlib,json,math,sys
from pathlib import Path
from PIL import Image,ImageDraw
run,base,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
d=json.loads((run/'trace.json').read_text())
src=base.read_bytes(); assert hashlib.sha256(src).hexdigest()==d['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
k=b'"af37_iskelet_kalkanli":{"m":17'
assert src.count(k)==1
i=src.index(k)+len(b'"af37_iskelet_kalkanli":')
m,_=json.JSONDecoder().raw_decode(src[i:i+1600].decode('utf8',errors='ignore'))
arc=json.loads(Path(__file__).with_name('archived-keys.json').read_text())
assert m['normal']==arc['normal'] and m['special']['keys']==arc['ward']
cases={}
for key,rs in d['rows'].items():
    w,t,l,c=key.split('-');l=int(l)
    uid=rs[0]['protected']
    assert len(rs)==56 and len(rs[0]['members'])==9,key
    assert [sum(v[4]==j for v in rs[0]['members']) for j in range(3)]==[3,3,3],key
    assert all(r['portal']==[39819,39819] and not r['err'] for r in rs),key
    U=lambda i:next(v for v in rs[i]['members'] if v[0]==uid)
    baseHP=U(0)[1]; ward=math.ceil(U(0)[2]*.22)
    assert U(23)[1]==baseHP and U(23)[5]==ward and U(23)[4]==l,key
    assert any(u[8] for r in rs[:24] for u in r['members'] if u[0]==uid),key
    assert all(not u[8] and u[5]==0 and u[1]==u[2] and u[7] for r in rs for u in r['members'] if u[0]!=uid),key
    domes=[(j,a) for j,r in enumerate(rs) for a in r['marks']]
    assert domes and all(a[0]==uid and a[1]==l and a[3]>0 for _,a in domes),key
    assert any(j<24 for j,_ in domes),key
    grave_max=max(len(r['graves']) for r in rs)
    if c=='kill':
        assert U(24)[1]==0 and not U(24)[7] and U(24)[5]==0 and grave_max==1,key
        assert all(j<24 for j,_ in domes),key
        assert rs[24]['graves'][0][:3]==[U(24)[3],t,l],key
    else:
        assert U(24)[1]==baseHP and U(24)[5]==ward-1 and grave_max==0,key
        assert any(j>=24 for j,_ in domes),key
    cases[key]={'member_id':uid,'ward':ward,'ward_after_hit':U(24)[5],'hp_after_hit':U(24)[1],'grave_count':grave_max,'domes':len(domes)}
assert len(cases)==24,(len(cases),cases.keys())
sheet=Image.new('RGB',(1040,1120),'#2a2626')
for n,(w,t,l,c) in enumerate(((740,'ally',0,'absorb'),(800,'enemy',1,'absorb'),(740,'ally',0,'kill'),(800,'enemy',1,'kill'))):
    for col,j in enumerate((22,29)):
        im=Image.open(run/f'{w}-{t}-{l}-{c}-{j}.webp').convert('RGB').resize((520,253))
        x,y=col*520,n*280
        sheet.paste(im,(x,y+25));ImageDraw.Draw(sheet).text((x+8,y+7),f'{w}x360 {t} {c} t{j}',fill='white')
sheet.save(out/'A14-DOKUZLU-KANIT.webp',quality=92)
obj={'sha':d['sha'],'normal_keys':len(arc['normal']),'shield_keys':len(arc['ward']),'cases':cases,'tick_count':sum(map(len,d['rows'].values()))}
(out/'SUMMARY.json').write_text(json.dumps(obj,indent=2)+'\n')
print(f'{len(cases)} A14 nine-member cases, {obj["tick_count"]} ticks')
