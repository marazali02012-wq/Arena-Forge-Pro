#!/usr/bin/env python3
"""Build a private controlled R4 candidate, not a game release."""
import hashlib, pathlib, re, sys
argv=sys.argv[1:]
assert len(argv)==3, 'usage: compose.py R4.html VERIFIED_M47_M57.html PRIVATE_OUTPUT.html'
r4,owners,out=map(pathlib.Path,argv)
raw=r4.read_bytes(); own=owners.read_bytes()
def sha(b): return hashlib.sha256(b).hexdigest()
pin='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
assert sha(raw)==pin
assert sha(own)=='50c4be4f6bc3ac2008ed451b907cc8b094a3be34d4e0a7228d3248b0f012fe0c'
def apply(x, pairs):
    for a,b in pairs:
        assert x.count(a)==1,(a,x.count(a))
        x=x.replace(a,b,1)
    return x
def intro(a, line):
    assert a.count(b'\n')==1
    x,y=a.split(b'\n')
    return a,x+b'\n'+line+b'\n'+y
m04=[
 intro(b" if(phase>=1&&phase<=3){\n   const range=d.phases[phase-1],a=u._af285A,b=u._af285B;",b"   if(d.m===4&&phase>=2&&u._af285C&&!u._af285C.data?.travel)return null;"),
 intro(b"  const def=AF285_DEFS[u.heroType];if(!def)return null;\n  const a=u._af285A||0,b=u._af285B||0;if(elapsed>b+.25)return null;",b"  // Only suppress a known local cast lacking a travel receipt; mirrored snapshots omit the cast record.\n  if(u.heroType==='afn_sicrayan_kocbasi'&&s>=AF285_CAST&&u._af285C&&!u._af285C.data?.travel)return null;")
]
a=b"const ground=(f.card==='afn_sicrayan_kocbasi'"
m25=[(a,b"const ground=(f.card==='afn_ocak_dovucusu'&&name==='fx_302_forge'&&from===0&&to===15)||(f.card==='afn_sicrayan_kocbasi'")]
a=b'  const A=af285At(f.lane,f.x0),B=af285At(f.lane,f.x1),M=AF285_CHAIN_META;'
m49=[(a,b'  const w=f.card===afM49Kind?afM49FX.get(f):null;\n  const A=af285At(f.lane,f.x0),B=af285At(f.lane,w?.confirmed?(w.x??f.x1):f.x1),M=AF285_CHAIN_META;')]
a=b'if(u.hp<=0||u._afBattleGhost)continue;\n  const mark=afM55Marks.get(u),w=afM55Winds.get(u);'
m55=[(a,a.replace(b'_afBattleGhost)',b'_afBattleGhost||u._afp177CaptiveBy)'))]
sets=[(m04,'c4f0448d88328aadca9788f900606ddffb09e84a1d70874d06debb28cf827736'),(m25,'3fef8579c854979e801b3f4ff48294a41af4b96ce3805f9a1c5795b1099b55c8'),(m49,'409d2d527c91a773a39d2688f3c63aa109d9273fb308cee0d9a2cb28174f3b02'),(m55,'f7a6fbabe3830a5bd25a7780d2c955eddd1a6bf712160eb0284113a12c1cf106')]
x=own
for edits,digest in sets:
    assert sha(apply(raw,edits))==digest
    x=apply(x,edits)
y=own
for edits,_ in reversed(sets): y=apply(y,edits)
assert x==y
for edits,_ in reversed(sets):
    y=apply(y,[(b,a) for a,b in reversed(edits)])
assert y==own
for token in (b'AF285_VFX.lib=function',b'AF285_VFX.chain_hop=function',b'AF285_VFX.vine_sprout=function',b'AF285_VFX.sheetfx = function',b'function afM55Draw(',b'function afA05Draw('):
    assert x.count(token)==1
assert b'const fn=AF285_VFX[f.k]' in x and b',afM55Draw,' in x
m=re.search(rb'/\* v2\.97 kalitesiz efektler.*?\*/\n([^\n]+)',x)
assert m and all((b'"'+k+b'"') not in m[1] for k in (b'lib',b'chain_hop',b'vine_sprout',b'sheetfx'))
assert b'"ice_spikes"' in m[1] and m[1].count(b'k==="ice_spikes"')==0
with out.open('xb') as f: f.write(x)
print(sha(x),len(x))
