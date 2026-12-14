"""Exact V328 touch candidate; private output optional, no writes by default."""
from pathlib import Path
import hashlib,json,os,re,subprocess,sys
src=Path(sys.argv[1]).read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
pin='54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8'
assert sha(src)==pin
a=b'const panelTopLocal=panelRect?panelRect.top-rect.top:H*.62;'
b=b'const panelTopLocal=panelRect?(panelRect.top-rect.top)*(H/Math.max(1,rect.height)):H*.62;'
x=b'if(y>panelTop-4||y<af310FieldTop()||!af310DragonOnField(y))return false;'
y=b'if(!Number.isFinite(x)||x<0||x>W||y>panelTop-4||y<af310FieldTop()||!af310DragonOnField(y))return false;'
start=src.rindex(b'function af327HandleTap(x,y){');end=src.index(b'/* ---------------- HUD',start)
st=src.index(b"canvas.addEventListener('pointerdown',e=>{");ed=src.index(b'// v3.24: the original card handler',st)
assert src[st:ed].count(a)==1 and src[start:end].count(x)==1
plan=sorted([(src.index(a,st,ed),a,b),(src.index(x,start,end),x,y)],reverse=True)
out=src
for spot,old,new in plan: out=out[:spot]+new+out[spot+len(old):]
rollback=out
for spot,old,new in reversed(plan):
 assert rollback[spot:spot+len(new)]==new
 rollback=rollback[:spot]+old+rollback[spot+len(new):]
assert rollback==src
h=sha(out)
assert h=='630277a5d8b39ef16e847e4a8b51d0bce0dc158645fddd866de0e4f7e24d5d09'
scripts=[k[1] for k in re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',out,re.I|re.S) if b in k[1] or y in k[1]]
assert len(scripts)==1
for js in scripts:subprocess.run(['node','--check'],input=js,check=True)
if len(sys.argv)==3:
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
print(json.dumps({'base':pin,'candidate':h,'bytes':len(out),'delta':len(out)-len(src),'reverse':sha(rollback),'changed_scripts':[sha(z) for z in scripts]}))
