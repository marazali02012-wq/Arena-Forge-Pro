"""Verify regression rollback and show (not infer) opponent timing changes."""
import hashlib
import json
from pathlib import Path
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
old=(root/'v311-stage/app/src/main/assets/www/index.html').read_bytes()
safe=(root/'flow-final.html').read_bytes()
sha=hashlib.sha256(safe).hexdigest()
assert sha=='8f3d0ee7cff4d567b66a370d7cb9f65678c8f68b0aa0946d66ad6f3b5d465597'
def segment(s,a,b):
    x=s.index(a);return s[x:s.index(b,x+len(a))]
for a,b in [(b'function pose(K,st,env)',b'function view(K,ux'),(b'function draw2D(ctx,K,M',b'const DPR_STEPS='),(b'function af320DrawHeroLegacy(u)',b'function af321Ready('),(b'const AF59_SELECTED_IDS',b'const AF59_ACTIVE_SET')]:
    assert segment(old,a,b)==segment(safe,a,b),a
drawing=segment(safe,b'function drawHero(u)',b'function af323Reach(')
cap=b'const cap=af310MeleeClearance(u,liveTgt)>.054?px*.22:px*.5;\n    lunge=Math.max(0,Math.min(cap,Math.abs(laneX(liveTgt.x)-x)-half-reach));'
prior=b'lunge=Math.max(0,Math.min(px*.5,Math.abs(laneX(liveTgt.x)-x)-half-reach));'
assert drawing.count(cap)==1
assert drawing.replace(cap,prior)==segment(old,b'function drawHero(u)',b'function af323Reach(')
assert all(x not in safe for x in (b'afMizrakLayers', b'afFallbackSkin', b'afHeroicVisualDX',b'afHeroicStrideRigs'))
assert all(x in safe for x in (b'function af311UsesGrave', b'function afHeroicDarkBossPending',b'gap<minDeployGap'))
def load(folder,mode):
    return json.loads((root/folder/'51150'/f'{mode}.json').read_text())
def t(d):
    return [round(o['t'],2) for o in d['botActions'] if o['ok'] and o['type']=='playCard']
rows=[]
selected=dict(arena='a',flag='a',dark='a',secret='a',tower='b',sky='b',boss='b',echo='b',campaign='b')
for m,g in selected.items():
    d=load('flow-final-'+g,m)
    assert d['sha']==sha and not d['errors'] and len(d['tally'])==1 and not d['summary']['playing'] and not d['summary']['errors'],m
    row={'mode':m,'time':d['summary']['time'],'won':d['tally'][0]['result']}
    if m in ('arena','flag'):
        row.update(firstOld=t(load('flow-old',m))[0],firstV312=t(load('v312-smoke',m))[0],firstCandidate=t(d)[0])
        assert row['firstCandidate']==row['firstOld']==5.16 and row['firstV312']==.76
        assert t(d) and all(y-x>=6.49 for x,y in zip(t(d),t(d)[1:]))
    if m=='dark':
        assert d['peak']['bosses'] and d['tally'][0]['snap']['bossDue'] is False
    rows.append(row)
visual=json.loads((root/'heroic-final-visual/result.json').read_text())
assert visual['hash']==sha and not visual['errors'] and len(visual['cases'])==6
assert all(c['hits']>0 and all(f['drawErrors']==0 for f in c['trace']) for c in visual['cases'])
oldcover=load('opening-v312','arena')
newcover=load('opening-final','arena')
assert newcover['sha']==sha and t(oldcover)[0]==.76 and t(newcover)[0]==5.16
print(json.dumps({'sha':sha,'battle_results':rows,'visual_comparisons':len(visual['cases'])},indent=2))
