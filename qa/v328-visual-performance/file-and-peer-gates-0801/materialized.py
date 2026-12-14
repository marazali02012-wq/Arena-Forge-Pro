"""Offline file-identity, structure and syntax gate for private V328-18; no browser or network."""
from pathlib import Path
from contextlib import ExitStack
import hashlib,json,mmap,re,stat,subprocess,sys

base,product=map(Path,sys.argv[1:])
sha=lambda b:hashlib.sha256(b).hexdigest()
pattern=re.compile(rb'(<script\b[^>]*>)(.*?)(</script\s*>)',re.I|re.S)
def layout(x):
 scripts=list(pattern.finditer(x));last=0;h=hashlib.sha256()
 for p in scripts:
  a,b=p.span(2)
  h.update(x[last:a]);last=b
 h.update(x[last:])
 return scripts,h.hexdigest()

with ExitStack() as ctx:
 a,b=[ctx.enter_context(mmap.mmap(ctx.enter_context(p.open('rb')).fileno(),0,access=mmap.ACCESS_READ)) for p in (base,product)]
 assert sha(a)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
 assert sha(b)=='97280b127ebb27eabb739bfafb1871ad4bafdd4a63594a372793f6e1a08d5ae8'
 assert len(b)==121580952
 assert stat.S_IMODE(product.stat().st_mode)==0o600
 aa,ha=layout(a);bb,hb=layout(b)
 assert len(aa)==len(bb)==116 and ha==hb
 changes=[];external=[]
 for i,(m,n) in enumerate(zip(aa,bb,strict=True)):
  assert m[1]==n[1] and m[3]==n[3]
  if re.search(rb'\bsrc\s*=',m[1],re.I):external.append(i);assert m[2]==n[2]
  if sha(m[2])==sha(n[2]):continue
  js=n[2]
  check=subprocess.run(['node','--check'],input=js,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  assert check.returncode==0,(i,check.stderr.decode(errors='replace')[-800:])
  changes.append({'zeroBasedIndex':i,'sha256':sha(js),'bytes':len(js)})
 assert [x['zeroBasedIndex'] for x in changes]==[29,32,33],changes
 print(json.dumps({'source':sha(a),'candidate':sha(b),'bytes':len(b),'privateMode':'0600','shellSHA256':hb,'sameScriptBodies':116-len(changes),'changedScripts':changes,'sameExternalScriptTags':len(external),'scope':'private exact HTML materialized; unchanged document tag order and bytes outside script bodies; Node syntax only; no browser/phone/network'}))
