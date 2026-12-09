import hashlib,json,re,sys
from pathlib import Path
P=Path(__file__).parent
A=Path(sys.argv[1])
src=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='3b82a40dd224d7c625b50e0d4de0540aba0d3a0e23ceb785e6868d29d8ba7856'
s=src.decode()
pieces=[]
for folder,js,table,start,end in [
 ('m56-fbx-spore-drum','drum.js','M56_WORK','function afM56Poly','// Pleated fungal'),
 ('m57-fbx-pearl-fan','fan.js','M57_RELOAD','function afM57Read','function afM57Shatter')]:
 d=A/folder
 raw=(d/'keys.json').read_bytes()
 keys=json.loads(raw)
 assert len(keys)>=8 and all(len(k)==3 for k in keys)
 old=(d/js).read_text()
 clamp=re.search(r'const afM5[67]Clamp=.*?;',old)[0]
 pieces.extend([f'// Archive sample SHA256: {hashlib.sha256(raw).hexdigest()}',f'const {table}='+json.dumps(keys,separators=(',',':'))+';',clamp,start+old.split(start,1)[1].split(end,1)[0]])
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1)
marker='function af285Draw(){'
edit(marker,'\n'.join(pieces)+(P/'props.js').read_text()+'\n'+marker)
marker="    if(P&&u.heroType==='afn_alize_bicakli'){try{af310AlizeCue(u,P);}catch(_){}}"
edit(marker,"    afBulkDrawProps(u);\n"+marker)
raw=s.encode()
Path(sys.argv[3]).write_bytes(raw)
print(hashlib.sha256(raw).hexdigest())
