import mmap,hashlib,sys,subprocess,json
from pathlib import Path
BASE='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
H=[
("""    if(t1){af285Dmg(u,t1,u.atk*.85,true,'#f7e3b5');af285Emit('bolt_hit',u,{x0:t1.x,life:.4});}""","""    const hit=(t,amount)=>{
      const pos=t.x,shield=t.absorbUntil>elapsed?t.absorb||0:0,ice=t._af264IceUntil>elapsed?t._af264Ice||0:0;
      const dealt=af285Dmg(u,t,amount,true,'#f7e3b5');
      return {pos,contact:dealt>0||(t.absorb||0)<shield||(t._af264Ice||0)<ice};
    };
    if(t1){const r=hit(t1,u.atk*.85);af285Emit('bolt_hit',u,{x0:r.contact?r.pos:t1.x,life:.4,b:+r.contact});}"""),
("""      af285Dmg(u,t2,u.atk*.70,true,'#f7e3b5');af285Knock(u,t2,.014);af285Delay(u,t2,.22);
      af285Emit('bolt_hit',u,{x0:t2.x,life:.45,a:1});""","""      const r=hit(t2,u.atk*.70);af285Knock(u,t2,.014);af285Delay(u,t2,.22);
      af285Emit('bolt_hit',u,{x0:r.contact?r.pos:t2.x,life:.45,a:1,b:+r.contact});"""),
('if(typeof afM30GroundTravel==="function")return afM30GroundTravel(f,p);}:k==="ability_burst"', 'if(typeof afM30GroundTravel==="function")return afM30GroundTravel(f,p);}:k==="bolt_hit"?function(f,p){if(f.card==="af37_arbaletci"&&f.b===1)return draw(f,p);}:k==="ability_burst"')
]
def sha(*xs):
 h=hashlib.sha256()
 for x in xs:h.update(x)
 return h.hexdigest()
def build(path, template):
 with open(path,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as d:
  assert len(d)==92541377 and sha(d)==BASE
  edits=[]
  for old,new in H:
   a=old.encode();b=new.encode();i=d.find(a);assert i>=0 and d.find(a,i+1)==-1 and d.find(b)==-1
   edits.append((i,i+len(a),a,b))
  v=memoryview(d);p=0;h=hashlib.sha256();r=hashlib.sha256()
  for a,b,old,new in edits:h.update(v[p:a]);r.update(v[p:a]);h.update(new);r.update(old);p=b
  h.update(v[p:]);r.update(v[p:]);assert r.hexdigest()==BASE;v.release()
  i=d.find(b'AF285_DEFS.af37_arbaletci={');j=d.find(b'\n};',i)+3;old=d[i:j];new=old
  for a,b in H[:2]:new=new.replace(a.encode(),b.encode())
  i=d.find(b'(function(){const n=function(){};for(const k of ["glow"');j=d.find(b'/* G06:',i);cl=d[i:j];assert cl.count(H[2][0].encode())==1
  i=d.find(b'AF285_VFX.bolt_hit=function');j=d.find(b'\n};',i)+3;painter=d[i:j]
  js=Path(__file__).with_name(template).read_bytes()
  for k,x in [(b'OLD',old),(b'NEW',new),(b'OLD_C',cl),(b'NEW_C',cl.replace(H[2][0].encode(),H[2][1].encode())),(b'PAINT',painter)]:js=js.replace(b'/* '+k+b' */',x)
  meta=dict(source=BASE,candidate=h.hexdigest(),delta=sum(len(b)-len(a) for a,b in H),rollback=True,changes=[(i,sha(o),sha(n)) for i,_,o,n in edits],painter=sha(painter))
  return js,meta
def run(path):
 js,meta=build(path,'fixture.js')
 check=subprocess.run(['node'],input=js,capture_output=True,check=False)
 assert check.returncode==0,check.stderr.decode()
 print(json.dumps(dict(meta,results=json.loads(check.stdout)),indent=2))
if __name__=='__main__':run(sys.argv[1])
