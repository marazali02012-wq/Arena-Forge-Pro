import json,tempfile,subprocess,sys
from pathlib import Path
from PIL import Image,ImageDraw
from gate import META,SPEC,CELL,inspect,digest,HERE

def make(root,alter=None):
    approved={'minion':META['minion'],'sourceSHA':META['sourceSHA'],'master':'SYNTHETIC-test-fixture-only',
              'review':'original-native-poses-reviewed','layers':{}}
    (root/'manifest.json').write_text(json.dumps(dict(META,master=approved['master'])))
    for name,r in SPEC['sheets'].items():
        dim=(CELL*r['cols'],CELL*r['rows'])
        body=Image.new('RGBA',dim)
        detail=body.copy(); db=ImageDraw.Draw(body);dd=ImageDraw.Draw(detail)
        for n,(l,t,ri,b) in enumerate(r['bbox3']):
            x,y=CELL*(n%r['cols']),CELL*(n//r['cols'])
            if alter: l,t,ri,b=alter(name,n,l,t,ri,b)
            db.rectangle((x+l,y+t,x+ri-1,y+b-1),fill=(98,51,n,255))
            dd.point((x+(l+ri)//2,y+(t+b)//2),fill=(217,205,165,255))
        for tag,im in [('body',body),('detail',detail)]:
            f=root/f'{name}.{tag}.png';im.save(f)
            approved['layers'][f.name]=digest(f.read_bytes())
        Image.alpha_composite(body,detail).save(root/f'{name}.png')
    return approved

def reject(fn,needle):
    try: fn()
    except ValueError as e: assert needle in str(e),(needle,str(e))
    else: raise AssertionError('accepted '+needle)

with tempfile.TemporaryDirectory(prefix='m07-gate-') as tmp:
    root=Path(tmp)/'package';root.mkdir()
    approvals=make(root)
    r=inspect(root,approvals)
    assert r['totals']['oldRGBABytes']==2048000 and r['totals']['rgbaBytes']==18432000
    trusted=Path(tmp)/'trusted.json';trusted.write_text(json.dumps(approvals))
    cli=[sys.executable,str(HERE/'gate.py'),str(root),str(trusted)]
    assert subprocess.run(cli,capture_output=True).returncode==0
    for key,bad in [('minion','M08'),('sourceSHA','stale'),('castHidden',False),('phases',[[24,6],[0,1],[30,10]]),('groundAnchor',188)]:
        f=root/'manifest.json';old=f.read_text();f.write_text(json.dumps({**json.loads(old),key:bad}))
        reject(lambda:inspect(root,approvals),'wrong source, character, pose or render metadata');f.write_text(old)
    reject(lambda:inspect(root,{**approvals,'master':'other-master'}),'no matching trusted')
    f=root/'CAST.png';f.touch()
    reject(lambda:inspect(root,approvals),'wrong file inventory');f.unlink()
    f=root/'idle.png';old=f.read_bytes()
    Image.new('RGBA',(320,160)).save(f)
    reject(lambda:inspect(root,approvals),'expected a static RGBA');f.write_bytes(old)
    im=Image.open(f).convert('RGBA');im.putpixel((130,75),(12,22,23,255));im.save(f)
    reject(lambda:inspect(root,approvals),'exact approved-layer composite');f.write_bytes(old)
    f=root/'idle.detail.png';old=f.read_bytes()
    Image.new('RGBA',(960,480)).save(f)
    reject(lambda:inspect(root,approvals),'not the approved authored layer')
    reject(lambda:inspect(root,{**approvals,'layers':{**approvals['layers'],f.name:digest(f.read_bytes())}}),'exact approved-layer composite')
    f.write_bytes(old)
    approvals=make(root,lambda name,n,l,t,r,b:(l,t,r,b+4) if name=='idle' and n==0 else (l,t,r,b))
    reject(lambda:inspect(root,approvals),'altered silhouette or contact')
    approvals=make(root,lambda name,n,l,t,r,b:(0,t,r,b) if name=='idle' and n==0 else (l,t,r,b))
    reject(lambda:inspect(root,approvals),'alpha overflow/padding')
    print('PASS: 1 full synthetic package; wrong source/identity/no CAST and anchor metadata, stale approvals, extra CAST file, 80px export, changed pixels, unapproved layers, floating/moved contact and alpha gutter rejected.')
    print(json.dumps(r['totals']))
