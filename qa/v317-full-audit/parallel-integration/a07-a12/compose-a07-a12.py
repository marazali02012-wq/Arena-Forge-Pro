#!/usr/bin/env python3
"""Exact A07 then A12 QA composition on Seven+Q08, no A01."""
import ast, sys
from pathlib import Path
from hashlib import sha256

def sha(raw): return sha256(raw).hexdigest()

def get(path, want):
    raw=Path(path).read_bytes()
    if sha(raw)!=want: raise ValueError('input hash mismatch: '+path)
    return raw

def review(raw, old, new, labels):
    for i,(x,y) in enumerate(zip(old,new,strict=True)):
        if raw.count(x)!=1: raise ValueError(f'{labels}[{i}] count {raw.count(x)}')
        raw=raw.replace(x,y,1)
    return raw

def apply(raw, hunks, label):
    x,y=zip(*hunks)
    return review(raw,x,y,label)

def reverse(raw,hunks):
    return apply(raw,[(y,x) for x,y in reversed(hunks)],'reverse')

stock,combined,pa,pb,out=sys.argv[1:]
stock=get(stock,'585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777')
base=get(combined,'3a2f63f9f2067668df71e6700d0764050a87f14efadad4ef4970451bb9b103b1')
a=get(pa,'77f3451f566e7a3968eb08c93c24bb7f853d84b8c778b263b95a3929a6168721')
b=get(pb,'fd15ec70926bd681f1a95dd62960e7e2c613890c8a3d62895b468d5fea66d4d6')
a=[tuple(ast.literal_eval(x).encode() for x in st.value.args) for st in ast.parse(a).body if isinstance(st,ast.Expr) and isinstance(st.value,ast.Call) and isinstance(st.value.func,ast.Name) and st.value.func.id=='r']
b=[tuple(x.encode() for x in h) for st in ast.parse(b).body if isinstance(st,ast.Assign) and isinstance(st.targets[0],ast.Name) and st.targets[0].id=='patches' for h in ast.literal_eval(st.value)]
assert len(a)==4 and len(b)==7
pa,pb=apply(stock,a,'A07'),apply(stock,b,'A12')
assert sha(pa)=='1f31e9cba5e52aef72bb6f1a1f5aab12ec558c0807e0e63a5f13775732ded9fc'
assert sha(pb)=='8c12de0de844e9059e17287bea9126ba2ca7aba5cadd1c4dab36685e2fa80152'
try:
    apply(apply(base,b,'A12'),a,'A07')
except ValueError as e:
    if str(e)!='A07[3] count 0': raise
    print('wrong order correctly refused: '+str(e))
else:
    raise ValueError('unexpected reverse order')
result=apply(apply(base,a,'A07'),b,'A12')
assert sha(result)=='8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351'
assert reverse(reverse(result,b),a)==base
start,end=result.index(b'function afp298Emit('),result.index(b'function afp298Emit(')+3500
body=result[start:end]
for marker in (b"u.heroType==='af37_buz_elementali'&&e.s===23&&when==='impact'",
               b"u.heroType==='afn_kapi_ustasi'&&e.s===2&&when==='impact'",
               b'if(!Number.isFinite(contact))continue;',b'if(gateAtlas&&!gate)continue;',
               b'lane: gate ? gate.lane : beat ? c.lane : u.lane'):
    assert body.count(marker)==1, marker
def q08(raw):
    start=raw.index(b'<script id="AFP_V320_Q08_RESULT_GUIDE">')
    return raw[start:raw.index(b'</script>',start)+9]
assert q08(result)==q08(base)
with Path(out).open('xb') as h: h.write(result)
print(sha(result),len(result),'; exact forward/reverse; Q08 preserved')

# Structural only; original A07 54059376 and A12 511070a3 tests are not
# combined platform acceptance. Q08 exact script preserved, not retested here.
# No A01, runtime promotion, Android, physical device or Play changes.
