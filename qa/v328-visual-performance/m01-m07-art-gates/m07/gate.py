#!/usr/bin/env python3
"""Offline pre-integration check. Trusted art approval must be established separately."""
import hashlib, io, json, sys
from pathlib import Path
from PIL import Image
HERE=Path(__file__).resolve().parent
SPEC=json.loads((HERE/'reference.json').read_text())
ID=SPEC['minion']
CELL=240
ALPHA=128
EDGE_TOL=6
FOOT_TOL=3
# The package proposes these exact positions; updating runtime geometry (outside this gate)
# still requires a separately tested patch.
META={'minion':ID,'sourceSHA':SPEC['sourceSHA'],'cell':CELL,'referenceHeight':147,'groundAnchor':189,
      'normal':[9,15],'phases':[[24,6],None,[30,10]],'castHidden':True}

def check(ok,reason):
    if not ok: raise ValueError(reason)

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def read_image(root,name,dimensions,exts):
    file=root/name
    check(file.is_file() and not file.is_symlink(),f'missing/nonregular file: {name}')
    raw=file.read_bytes()
    img=Image.open(io.BytesIO(raw))
    check(img.format in exts and img.size==dimensions and img.mode=='RGBA' and getattr(img,'n_frames',1)==1,
          f'{name}: expected a static RGBA {dimensions} image; got {img.format} {img.mode} {img.size}')
    return raw,img.copy()

def inspect(root,approved):
    meta=json.loads((root/'manifest.json').read_text())
    check(set(meta)==set(META)|{'master'},'manifest fields or hidden CAST sheet present')
    check(all(meta[k]==v and type(meta[k]) is type(v) for k,v in META.items()),'wrong source, character, pose or render metadata')
    check(set(approved)=={'minion','sourceSHA','master','review','layers'} and approved['minion']==ID
          and approved['sourceSHA']==META['sourceSHA'],'trusted approval identity/source mismatch')
    check(isinstance(meta['master'],str) and len(meta['master'].strip())>=8 and meta['master']==approved['master']
          and approved['review']=='original-native-poses-reviewed','no matching trusted master approval')
    expected_layers={f'{name}.{layer}.png' for name in SPEC['sheets'] for layer in ('body','detail')}
    expected={f'{name}.png' for name in SPEC['sheets']}|expected_layers|{'manifest.json'}
    check({p.name for p in root.iterdir()}==expected,'wrong file inventory (missing, extra, or CAST art)')
    check(set(approved['layers'])==expected_layers,'trusted layer inventory mismatch')
    results={}
    flat_diff={}
    for name,ref in SPEC['sheets'].items():
        dim=(CELL*ref['cols'],CELL*ref['rows'])
        raw,flat=read_image(root,name+'.png',dim,{'PNG'})
        layers=[]
        for layer in ('body','detail'):
            ln=f'{name}.{layer}.png'
            layer_raw,img=read_image(root,ln,dim,{'PNG'})
            check(approved['layers'][ln]==digest(layer_raw),f'{ln}: not the approved authored layer')
            layers.append(img)
        merged=Image.alpha_composite(*layers)
        check(merged.tobytes()==flat.tobytes(),f'{name}: exported pixels must be exact approved-layer composite')
        for n,refbox in enumerate(ref['bbox3']):
            x,y=CELL*(n%ref['cols']),CELL*(n//ref['cols'])
            rect=(x,y,x+CELL,y+CELL)
            a=flat.crop(rect).getchannel('A')
            body=layers[0].crop(rect).getchannel('A')
            detail=layers[1].crop(rect).getchannel('A')
            full=a.getbbox(); opaque=a.point(lambda v:255 if v>=ALPHA else 0).getbbox()
            check(full and opaque and body.getextrema()[1]>=ALPHA and detail.getbbox(),f'{name}/{n}: missing pose/body/detail')
            check(all(v>=3 for v in (full[0],full[1],CELL-full[2],CELL-full[3])),f'{name}/{n}: alpha overflow/padding')
            for k,(got,want) in enumerate(zip(opaque,refbox)):
                check(abs(got-want)<=(FOOT_TOL if k==3 else EDGE_TOL),
                      f'{name}/{n}: altered silhouette or contact: {opaque} vs {refbox}')
            # For living/ground phases, low alpha cannot hide a displaced painted heel.
            low=a.point(lambda v:255 if v>=16 else 0).getbbox()
            check(low and low[3]<=refbox[3]+FOOT_TOL+3,f'{name}/{n}: ghost ink below measured contact')
        results[name]={'encodedBytes':len(raw),'encodedDelta':len(raw)-ref['oldBytes'],'sha256':digest(raw),
                       'rgbaBytes':dim[0]*dim[1]*4,'oldRGBABytes':dim[0]*dim[1]*4//9}
    totals={k:sum(row[k] for row in results.values()) for k in ('encodedBytes','encodedDelta','rgbaBytes','oldRGBABytes')}
    totals['rgbaDelta']=totals['rgbaBytes']-totals['oldRGBABytes']
    return {'status':'PREINTEGRATION_PASS','meta':META,'sheets':results,'totals':totals,
            'scope':'flat exports only; decoded RGBA estimate, excludes cache/compositor; no APK/Android/visual acceptance'}
if __name__=='__main__':
    try:
        if len(sys.argv)!=3: raise ValueError('usage: gate.py PACKAGE_DIR TRUSTED_APPROVAL_JSON (outside package)')
        root,approve=map(Path,sys.argv[1:])
        check(not approve.resolve().is_relative_to(root.resolve()),'approval must be independent of candidate package')
        print(json.dumps(inspect(root,json.loads(approve.read_text())),indent=2))
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(f'REJECT: {e}',file=sys.stderr); sys.exit(1)
