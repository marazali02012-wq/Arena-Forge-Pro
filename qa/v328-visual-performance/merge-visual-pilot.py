from pathlib import Path
import hashlib, re, json, sys
from PIL import Image
import io,base64
ROOT=Path(__file__).parent
PINS=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','2d86a78ef57f0cf42d47bce18f10dffd813cf91464bdfa59ea78024495220513','0ea845ce8f162335e919a39cc870660165b0d91b74cbdc45103ce726f65b4e30']
def sha(b):return hashlib.sha256(b).hexdigest()
def one(pattern,s):
    matches=list(re.finditer(pattern,s));assert len(matches)==1,(pattern,len(matches));return matches[0][0]
def merge(base,a05,other):
    assert [sha(x) for x in (base,a05,other)]==PINS
    patterns_a05=[rb'const afA05Sheets = \{.*?\};\n',rb'ctx\.drawImage\(im,frame%sh\.cols\*c,Math\.floor\(frame/sh\.cols\)\*c,c,c,-c\*scale/2,-ground\*scale,c\*scale,c\*scale\);']
    edits1=[(one(patterns_a05[0],base),one(patterns_a05[0],a05)),(one(patterns_a05[1],base),one(rb'if\(sh\.trim\)\{const \[tx,ty,tw,th\]=sh\.trim;[^\n]+?\}else ctx\.drawImage\(im,frame%sh\.cols\*c,Math\.floor\(frame/sh\.cols\)\*c,c,c,-c\*scale/2,-ground\*scale,c\*scale,c\*scale\);',a05))]
    edits2=[]
    for key,img in [('afA08Atlas','afA08Image'),('afA09Atlas','afA09Image'),('afA10SpriteAtlas','afA10SpriteImage'),('afA11Atlas','afA11Image'),('afA12Atlas','afA12Image')]:
        for p in [rb'const '+key.encode()+rb'="data:image/png;base64,[^"]+"',rb'ctx\.drawImage\('+img.encode()+rb',[^;]+;']:
            edits2.append((one(p,base),one(p,other)))
    def apply(raw,edits):
        for a,b in edits:
            assert raw.count(a)==1 and a!=b
            raw=raw.replace(a,b,1)
        return raw
    assert apply(base,edits1)==a05 and apply(base,edits2)==other
    out=apply(base,edits1+edits2)
    assert apply(out,[(b,a) for a,b in reversed(edits1+edits2)])==base
    assert apply(other,edits1)==out and apply(a05,edits2)==out
    return out,{'sha256':sha(out),'bytes':len(out),'saved':len(base)-len(out),'exact_edits':len(edits1+edits2),'reverse_exact':True,'both_orders_equal':True}
if __name__=='__main__':
    out,report=merge(*[Path(x).read_bytes() for x in sys.argv[1:4]])
    with open(sys.argv[4],'xb') as f:f.write(out)
    print(json.dumps(report))
