from pathlib import Path
from hashlib import sha256
import ast,sys
base,stock,script1,script2,root=map(Path,sys.argv[1:])
def sha(b):return sha256(b).hexdigest()
h='c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e'
raw=base.read_bytes(); assert sha(raw)==h
original=stock.read_bytes(); assert sha(original)=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
scripts=[script1.read_bytes(),script2.read_bytes()]
assert [sha(s) for s in scripts]==['6e907f078847c4255280b07864b61cd4aed84b196da8cb33551d840f8dc658d9','3e310b1cacb0fb71f6a37689c8ac9eb4448da1a7965e78a093ebafce68f27349']
edits=[tuple(ast.literal_eval(a).encode() for a in node.value.args) for f in scripts for node in ast.parse(f).body if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='once']
assert len(edits)==7
def go(doc,edits):
 for a,b in edits:
  assert doc.count(a)==1,a[:80]
  doc=doc.replace(a,b,1)
 return doc
assert sha(go(original,edits[:4]))=='d708e4ce52391a949e084f8c02e1049e9d2760647a758d1862c75d8904f0766b'
assert sha(go(original,edits))=='5283f97c0e5f47a192ca0b186433bc225557cc1df655e809bd4b031ab7864413'
red=go(raw,edits)
assert sha(red)=='f84b037617dd52de3db786b981c3329a6570b8df86611e92a13f3897392ea2c2'
old=b'    if(!Number.isSafeInteger(f.a)||f.a<1||!Number.isSafeInteger(f.b)||f.b<1)return;'
new=b"""    const worldArrow=()=>{
      if(!Number.isFinite(f.x0)||!Number.isFinite(f.x1))return;
      const a=af285At(f.lane,f.x0),b=af285At(f.lane,f.x1);
      af321DrawShot({kind:'arrow',team:f.team,color:'#b3efff'},a.x,a.y-a.px*.55,b.x,b.y-b.px*.55,p,1);
    };
    if(!Number.isSafeInteger(f.a)||f.a<1||!Number.isSafeInteger(f.b)||f.b<1)return worldArrow();"""
old2=b'      if(!u||u.heroType!==f.card||u.lane!==f.lane)return;'
new2=b'      if(!u||u.heroType!==f.card||u.lane!==f.lane)return worldArrow();'
compat=[(old,new),(old2,new2)]
result=go(red,compat)
assert go(result,((b,a) for a,b in reversed(edits+compat)))==raw
root.mkdir(exist_ok=True)
for n,x in (('red.html',red),('candidate.html',result)):
 p=root/n
 with p.open('xb') as f:f.write(x)
 print(n,sha(x),len(x))
