"""QA only. Usage: python combined-render-wk2-326.py FL3.html output.html"""
from pathlib import Path
import hashlib,runpy,subprocess,json,sys
root=Path(__file__).resolve().parent
base=Path(sys.argv[1]).read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(base)=='a210e0a485a74e3f230c08a88f881e245df6d1a1797c2dc165330862dc6ef4b4'
a=runpy.run_path(str(root/'reservation326-fl3.py'))['EDITS']
b=runpy.run_path(str(root/'depth326-fl3.py'))['EDITS']
mod=root.parent/'phase28-claude-fbx'/'wk2-walk.cjs'
c=json.loads(subprocess.check_output(['node','-e',f'process.stdout.write(JSON.stringify(require({json.dumps(str(mod))}).edits))']))
def apply(raw,edits):
    s=raw.decode('utf8')
    for old,new in edits:
        assert s.count(old)==1 and new not in s
        s=s.replace(old,new)
    return s.encode('utf8')
assert sha(apply(base,a+b))=='dbae276cece329cb69284feec6fd27e51c7e8ee6c9963dc31250b9a5dbf1ece9'
assert sha(apply(base,c))=='023539ce53d831a650799b993f8a554fa1a1c5b30c26d0b9216ddfd6937fd1c9'
x=apply(base,a+b+c)
assert x==apply(base,c+b+a)
r=x.decode('utf8')
for old,new in reversed(a+b+c):
    assert r.count(new)==1
    r=r.replace(new,old)
assert r.encode('utf8')==base
assert sha(x)=='f67d6ec5d22a1ca8e5185166ff6266ab6b0f232d5fa61c85e27a4fc20717c29e'
with open(sys.argv[2],'xb') as f:f.write(x)
print(len(x),sha(x))
