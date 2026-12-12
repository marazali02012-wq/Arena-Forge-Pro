"""Extract exact renderer and hook/impact/pull source, then drive Node endpoints, without full copy."""
import hashlib,json,mmap,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
PIN='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
sha=lambda a:hashlib.sha256(a).hexdigest()
spans=[(b'const M59_THRUST=',b'\n'),(b'const afM59Kind=',b'function afM59Draw()'),(b'function afM59Draw()',b'\n}'),(b'function af285PullStart(',b'\n}'),(b'function af285HookStep(',b'\n}'),(b'function af285Impact(',b'\n}'),(b'AF285_DEFS.afn_zincir_kiran={',b'\n};')]
parts=[]
with open(sys.argv[1],'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as raw:
 assert sha(raw)==PIN
 for a,b in spans:
  i=raw.find(a);assert i>=0 and raw.find(a,i+1)<0
  j=raw.find(b,i+len(a))+(0 if b.startswith(b'function') else len(b));assert 0<j-i<22000
  parts.append(raw[i:j].decode())
 insertions=[
  (b'function afM59Draw(){',0,b'const afM59Handoff=new WeakMap();\n'),
  (b"  if(n)out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k.end]);",0,b'  if(n)afM59Handoff.set(k,{x:(A[0]-a.x)/x,y:(A[1]-a.y)/x,t:elapsed,w:W,h:H,lane:c.lane,dir:d});\n'),
  (b'  const A=[a.x+d*s*(.16+dx*.24),a.y-s*(.47+dy*.18)],B=[b.x,b.y-b.px*.48];',len(b'  const A=[a.x+d*s*(.16+dx*.24),a.y-s*(.47+dy*.18)],B=[b.x,b.y-b.px*.48];'),b'\n  const cast=u._af285C,hook=cast?.data?.hook,socket=hook&&afM59Handoff.get(hook);\n  if(socket&&cast.done&&cast.data.contact===t&&hook.visual.b===1&&socket.lane===fx.lane&&socket.dir===d&&socket.w===W&&socket.h===H&&k.start>=socket.t&&k.start-socket.t<=.12){\n   const blend=1-Math.min(1,Math.max(0,elapsed-k.start-.04)/.10);\n   A[0]+=blend*(a.x+s*socket.x-A[0]);A[1]+=blend*(a.y+s*socket.y-A[1]);\n  }')]
 a=raw.find(spans[2][0]);b=raw.find(spans[2][1],a)+2
 block=raw[a:b]; altered=block; ed=[]
 for key,shift,new in insertions:
  i=raw.find(key);assert a<=i<b and raw.find(key,i+1)<0
  i+=shift;ed.append((i,new))
 for i,new in reversed(ed):o=i-a;altered=altered[:o]+new+altered[o:]
 h=hashlib.sha256();v=memoryview(raw);prior=0
 for i,new in ed:h.update(v[prior:i]);h.update(new);prior=i
 h.update(v[prior:]);del v
 recipe={'source':PIN,'candidate':h.hexdigest(),'delta':len(altered)-len(block),'edits':[{'offset':i,'prev48':sha(raw[i-48:i]),'next48':sha(raw[i:i+48]),'insert':new.decode()} for i,new in ed]}
 restored=altered;shift=recipe['delta']
 for i,new in reversed(ed):
  shift-=len(new);o=i-a+shift;assert restored[o:o+len(new)]==new;restored=restored[:o]+restored[o+len(new):]
 assert restored==block
r=subprocess.run(['node',str(D/'m59-rc12-endpoint.cjs')],input=json.dumps({'pin':PIN,'src':parts,'patch':altered.decode(),'recipe':recipe}),text=True,capture_output=True)
print(r.stdout,end='')
if r.returncode:sys.stderr.write(r.stderr);sys.exit(r.returncode)
