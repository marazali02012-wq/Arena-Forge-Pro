"""M39 current pinned restore of delayed full-absorption cue, exact source."""
import hashlib,json,mmap,sys,subprocess
from pathlib import Path
BASE="f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5"
OLD=b"""      af285Dmg(u,t,u.atk*.87,false,'#d2b1ff');
      af285Effect(u,'ability_burst',t.x,.36,5,.77);"""
NEW=b"""      const x=t.x,lane=t.lane,shield=t.absorbUntil>elapsed?t.absorb||0:0,ice=t._af264IceUntil>elapsed?t._af264Ice||0:0;
      const dealt=af285Dmg(u,t,u.atk*.87,false,'#d2b1ff');
      if(dealt>0||(t.absorb||0)<shield||(t._af264Ice||0)<ice)
        af285Emit('m39_contact',u,{lane,x0:x,life:.36,a:5,b:.77});"""
DEFIN=b"AF285_DEFS.mage={"
DRAW=b"""const afM39ContactDraw=AF285_VFX.ability_burst;
AF285_VFX.m39_contact=function(f,p){if(f.card==='mage')afM39ContactDraw(f,p);};
"""+DEFIN
HUNKS=[(DEFIN,DRAW),(OLD,NEW)]
D=Path(__file__).resolve().parent
def sha(*parts):
 h=hashlib.sha256()
 for p in parts:h.update(p)
 return h.hexdigest()
def cut(d,a,b):
 i=d.find(a);assert i>=0 and d.find(a,i+1)<0
 j=d.find(b,i+len(a));assert i<j<=i+6000
 return d[i:j]
def run(p):
 with Path(p).open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as d:
  assert len(d)==92547781 and sha(d)==BASE
  edits=[]
  for old,new in HUNKS:
   i=d.find(old);assert i>=0 and d.find(old,i+1)<0 and d.find(new)<0
   edits.append((i,old,new))
  h=hashlib.sha256();r=hashlib.sha256();v=memoryview(d);p=0
  try:
   for i,old,new in sorted(edits):
    h.update(v[p:i]);r.update(v[p:i]);h.update(new);r.update(old);p=i+len(old)
   h.update(v[p:]);r.update(v[p:]);cand=h.hexdigest();assert r.hexdigest()==BASE
  finally:v.release()
  keys=[
   ('def',b'AF285_DEFS.mage={',b'\n\nfor(const [type,def]'),
   ('valid',b'function af285ValidTarget(',b'\n\nfunction af285BoneWall'),
   ('ice',b'function af264IceHit(',b'\n}'),
   ('incoming',b'function af327Incoming(',b'\nfunction af327DealDamage'),
   ('damage',b'function af327DealDamage(',b'\nfunction af264HealAmount'),
   ('dmg',b'function af285Dmg(',b'\nfunction af285Stun'),
   ('timed',b'function af327Timed(',b'\nfunction af327AddDot'),
   ('impact',b'function af285Impact(u,def,c){',b'\n}'),
   ('flow',b'function af285Later(','\n/* ---- görsel olay kuyruğu'.encode()),
   ('emit',b'function af285Emit(',b'\nfunction af285NetFx'),
   ('effects',b'function af285Effect(',b'\nfunction af285AreaHit'),
   ('seal',b'AF285_VFX.arcane_seal=function(f,p){',b'\nAF285_DEFS.mage='),
   ('paint',b'AF285_VFX.ability_result=function',b'\nAF285_VFX.fizzle'),
   ('pos',b'function af285Pos(',b'\nfunction af285Unit'),
   ('glow',b'function af327Glow(',b'\nfunction af327Ring'),
  ]
  actual={k:cut(d,a,b)+(b'\n}' if b==b'\n}' else b'') for k,a,b in keys}
  clean=cut(d,b'(function(){const n=function(){};for(const k of ["glow"',b'/* G06:')
  actual['cleanup']=clean
  color=b"var AF285_COLORS="
  i=d.find(color);assert i>=0 and d.find(color,i+1)<0
  actual["colors"]=d[i:d.find(b';',i)+1]
  old=actual['def'];candidate=old
  for a,b in HUNKS:
   assert candidate.count(a)==1
   candidate=candidate.replace(a,b,1)
  restored=candidate
  for a,b in reversed(HUNKS):restored=restored.replace(b,a,1)
  assert restored==old
  actual['candidate']=candidate
  def meta(k):return sha(actual[k])
  return {"source":BASE,"candidate":cand,"rollback":BASE,"delta":sum(len(b)-len(a) for a,b in HUNKS),"edits":[{"offset":i,"old":sha(a),"new":sha(b)} for i,a,b in edits],"painter":meta("paint"),"cleanup":meta("cleanup"),"scope":"Actual source handler, incoming shield and ice, observer, generic painter, cleanup; isolated adapters and positions, no full-match acceptance."},{k:s.decode() for k,s in actual.items()}
if __name__=='__main__':
 r,src=run(sys.argv[1])
 out=subprocess.run(['node',str(D/'fixture.cjs')],input=json.dumps(src),text=True,capture_output=True)
 if out.returncode:sys.stderr.write(out.stderr);raise SystemExit(out.returncode)
 print(json.dumps(dict(r,**json.loads(out.stdout)),indent=2))
