"""Exact RC1.3F M38 single confirmed-contact sheet; emits no full HTML."""
import hashlib, json, mmap, sys, subprocess
from pathlib import Path

BASE = "f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5"
DEF = b"AF285_DEFS.afn_donuk_mizrakci={"
HUNKS = [
(DEF, b"const afM38Contact=new WeakMap();\n"+DEF),
(b"""    if(valid(t,.31))af285Dmg(u,t,u.atk*.95,true,'#b8efff');
    const next=c.data.next;
    af285Later(.10,()=>{
      if(valid(next,.37)&&af285Dir(u)*(next.x-origin())>0)
        af285Dmg(u,next,u.atk*.63,true,'#9ae6ff');
    });""", b"""    const visual={x:null,lane:c.lane,late:null};
    afM38Contact.set(c,visual);
    const hit=(v,amount,color)=>{
      const x=v.x,shield=v.absorbUntil>elapsed?v.absorb||0:0,ice=v._af264IceUntil>elapsed?v._af264Ice||0:0;
      const dealt=af285Dmg(u,v,amount,true,color);
      if(visual.x===null&&(dealt>0||(v.absorb||0)<shield||(v._af264Ice||0)<ice)){
        visual.x=x;
        const late=visual.late;visual.late=null;
        if(late)late();
      }
    };
    if(valid(t,.31))hit(t,u.atk*.95,'#b8efff');
    const next=c.data.next;
    af285Later(.10,()=>{
      if(valid(next,.37)&&af285Dir(u)*(next.x-origin())>0)
        hit(next,u.atk*.63,'#9ae6ff');
    });"""),
(b"""    afp298Img(e.s);
    const dir = u.team === 'ally' ? 1 : -1;""", b"""    const frost=u.heroType==='afn_donuk_mizrakci'&&e.s===32&&when==='impact';
    const contact=frost&&afM38Contact.get(c);
    if(frost&&!contact)continue;
    if(frost&&contact.x===null){
      contact.late=()=>afp298Emit(u,c,'impact');
      continue;
    }
    afp298Img(e.s);
    const dir = u.team === 'ally' ? 1 : -1;"""),
(b"""    if(gate)x=gate.x;
    if(puppet)x=puppet.t.x;""",b"""    if(gate)x=gate.x;
    if(puppet)x=puppet.t.x;
    if(frost)x=contact.x;"""),
(b"""lane: gate ? gate.lane : beat ? c.lane : u.lane, x0: e.an""",b"""lane: frost ? contact.lane : gate ? gate.lane : beat ? c.lane : u.lane, x0: e.an"""),
]

def sha(*chunks):
 h=hashlib.sha256()
 for v in chunks: h.update(v)
 return h.hexdigest()
def atom(d,start,end):
 i=d.find(start);assert i>=0 and d.find(start,i+1)<0
 j=d.find(end,i);assert j>i
 return d[i:j]
def build(path):
 with open(path,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as d:
  assert len(d)==92547781 and sha(d)==BASE
  edits=[]
  for a,b in HUNKS:
   i=d.find(a);assert i>=0 and d.find(a,i+1)<0 and d.find(b)<0
   edits.append((i,a,b))
  v=memoryview(d); h=hashlib.sha256(); r=hashlib.sha256(); p=0; pos=[]
  for i,a,b in sorted(edits):
   h.update(v[p:i]);r.update(v[p:i]);h.update(b);r.update(a);p=i+len(a)
   pos.append(dict(offset=i,old=sha(a),new=sha(b),delta=len(b)-len(a)))
  h.update(v[p:]);r.update(v[p:]);v.release()
  assert r.hexdigest()==BASE
  verify={"source":BASE,"candidate":h.hexdigest(),"rollback":r.hexdigest(),"delta":sum(x["delta"] for x in pos),"edits":pos}
  old={ "handler":atom(d,DEF,b'\n\nAF285_DEFS.'), "emitter":atom(d,b'function afp298Emit(',b'\nAF285_VFX.sheetfx'), "impact":atom(d,b'function af285Impact(u,def,c){',b'\n}')+b'\n}', "painter":atom(d,b'AF285_VFX.sheetfx = function',b'\n/* Lav Golemi:'), "definitions":d[d.rfind(b'\n',0,d.find(b'  afn_donuk_mizrakci:    [{s:19'))+1:d.find(b'\n',d.find(b'  afn_donuk_mizrakci:    [{s:19'))]}
  old["combat"]=b'\n'.join(atom(d,b'function '+n+b'(',b'\n}')+b'\n}' for n in (b'af285Dmg',b'af327DealDamage',b'af327Incoming',b'af264IceHit',b'af285Emit',b'af285Later'))
  new=old.copy()
  for a,b in HUNKS:
   k=[k for k, s in new.items() if a in s];assert len(k)==1
   new[k[0]]=new[k[0]].replace(a,b,1)
  for a,b in reversed(HUNKS):
   k=[k for k,s in new.items() if b in s];assert len(k)==1
   new[k[0]]=new[k[0]].replace(b,a,1)
  assert new==old
  for a,b in HUNKS:
   for k,s in new.items():
    if a in s:new[k]=s.replace(a,b,1);break
  text=lambda m:{k:v.decode() for k,v in m.items()}
  return verify, text(old), text(new)
if __name__=="__main__":
 pin,a,b=build(sys.argv[1])
 if len(sys.argv)>2:
  print(json.dumps({'pins':pin,'old':a,'new':b},indent=2,ensure_ascii=False))
 else:
  r=subprocess.run(['node',str(Path(__file__).with_name('fixture.cjs'))],input=json.dumps([a,b]),text=True,capture_output=True)
  if r.returncode:sys.stderr.write(r.stderr);raise SystemExit(r.returncode)
  print(json.dumps(dict(pin,**json.loads(r.stdout)),indent=2))
